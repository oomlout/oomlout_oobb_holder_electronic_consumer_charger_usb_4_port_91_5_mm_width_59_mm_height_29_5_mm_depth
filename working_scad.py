"""Split the OOBB mount into three bed-level solids."""
from catalogue import ROOT, records, read_yaml
from working_oomp import write_text
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import trimesh

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compile_mesh(code):
    exe = os.getenv("OPENSCAD_EXE") or shutil.which("openscad") or "C:/Program Files/OpenSCAD (Nightly)/openscad.exe"
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root/"part.scad").write_text(code,encoding="utf-8")
        cmd = [exe,"--hardwarnings","--export-format","binstl","-o","part.stl","part.scad"]
        result = subprocess.run(cmd,cwd=root,capture_output=True,timeout=75,
                                creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
        if result.returncode or b"ERROR:" in result.stderr or b"WARNING:" in result.stderr:
            raise RuntimeError(result.stderr.decode(errors="replace")[-550:])
        mesh = trimesh.load_mesh(root/"part.stl")
        if not mesh.is_volume:
            mesh.update_faces(mesh.area_faces>0)
            mesh.remove_unreferenced_vertices()
        if not mesh.is_volume:
            raise ValueError("OpenSCAD produced an open mesh")
        return mesh


def parameters(d):
    straps = [s["x"] for s in d["printed_pieces"][1:]]
    return f"""// Dimensions in millimetres. USB end at positive X.
$fn = 50;
w = {15*d['width']-1};
h = {15*d['height']-1};
r = {d['corner_radius']};
b = {d['base_depth']};
floor_z = {d['seat_z']};
z = {d['depth']};
strap = {d['strap_width']};
rail_x = {straps};
gap = {d['clear_height']};
opening = {d['clear_width']};
seat_length = {d['clear_length']};
x = {d['mount_x']};
mount_y = {d['mount_y']};
fastener_y = {d['join_y']};
aux_y = {d['auxiliary_rows']};
small_y = {d['small_rows']};
bolt = {d['screw_length']};
nut = {d['nut_depth']};
hex_r = {d['nut_radius']};
bore = {d['bore_radius']};
head = {d['head_radius']};
layer = {d['bridge_layer']};
"""


MODULES = """
module blank(width, height, depth) {
    hull()
        for (i=[-1,1], j=[-1,1])
            translate([i*(width/2-r),j*(height/2-r),0]) cylinder(h=depth,r=r);
}

module bridge() {
    translate([-1.75,-3.25,0]) cube([3.5,6.5,layer]);
    translate([-1.75,-1.75,layer]) cube([3.5,3.5,layer]);
}

module base() {
    difference() {
        blank(w,h,b);
        translate([-seat_length/2,-opening/2,floor_z]) cube([seat_length,opening,b]);
        for (i=[-x,x]) {
            for (j=[-mount_y,mount_y]) translate([i,j,0]) {
                cylinder(h=b,r=2.125);
                translate([0,0,b-3]) cylinder(h=3,r1=2.125,r2=3.75);
            }
            for (j=small_y) translate([i,j,0]) cylinder(h=b,r=bore);
            for (j=aux_y) translate([i,j,0]) cylinder(h=b,r=3.25);
        }
        for (i=rail_x,j=[-fastener_y,fastener_y]) translate([i,j,0]) {
            cylinder(h=b,r=bore);
            cylinder(h=nut,r=hex_r,$fn=6);
            translate([0,0,nut]) bridge();
        }
    }
}

module rail() {
    difference() {
        translate([0,0,b]) blank(strap,h,z-b);
        translate([-strap,-opening/2,0]) cube([2*strap,opening,floor_z+gap]);
        for (j=[-fastener_y,fastener_y]) translate([0,j,0]) {
            cylinder(h=z,r=bore);
            translate([0,0,bolt]) cylinder(h=z-bolt,r=head);
            translate([0,0,bolt]) mirror([0,0,1]) bridge();
        }
    }
}

module print_rail() {
    translate([0,0,z]) rotate([180,0,0]) rail();
}
"""


def bed_x(d,index):
    return (0,1,-1)[index-1] * ((15*d["width"]-1+d["strap_width"])/2+10)


def source(d,mode):
    header = parameters(d)+MODULES
    if mode == "layout":
        lines = ["base();"]
        for index in (2,3):
            lines.append(f"translate([{bed_x(d,index):g},0,0]) print_rail();")
        return header+"\n".join(lines)+"\n"
    calls = {"base":"base();","usb":"print_rail();","power":"print_rail();",
             "assembly":"base();\nfor (i=rail_x) translate([i,0,0]) rail();"}
    return header+calls[mode]+"\n"


def publish(folder,code,count):
    folder.mkdir(exist_ok=True,parents=True)
    mesh = compile_mesh(code)
    if mesh.body_count != count or any(abs(m.bounds[0,2])>.00001 for m in mesh.split()):
        raise ValueError(folder)
    write_text(folder/"3dpr.scad",code)
    mesh.export(folder/"3dpr.stl")


def main(**kwargs):
    kwargs.setdefault("filter","")
    for folder,p in records(ROOT,kwargs["filter"]):
        d = p["oobb_details"]
        for item in d["printed_pieces"]:
            publish(folder/f"part_{item['index']}",source(d,item["role"]),1)
        publish(folder,source(d,"layout"),3)
        write_text(folder/"assembly.scad",source(d,"assembly"))


if __name__=="__main__":
    main()
