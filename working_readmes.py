"""Build navigation and instructions from the active holder definition."""
from pathlib import Path
import shutil

from catalogue import ROOT,records
from working_populate import URL
from working_oomp import write_text

NOTICE = "AI-generated CAD illustrations. Physical fit, retention and load capacity remain untested."


def publish(folder,p):
    d = p["oobb_details"]
    rel = folder.relative_to(ROOT).as_posix()
    link = f"{URL}/raw/main/{rel}/assembly/assembly_instructions.html"
    model = d["model"]
    case = " × ".join(f"{n:g}" for n in d["device_mm"])
    source = d["hardware"]["charger"]["identity_source"]
    pitch = f"{2*d['mount_x']:g} × {2*d['mount_y']:g}"
    w,h = 15*d["width"]-1,15*d["height"]-1
    evidence = (f"The [RP-PC024 guide]({source}) lists {case} mm." if d["manual_size"] else
                f"The [original design]({source}) assumes {case} mm. The RP-PC024 manual describes a thinner case.")
    summary = f"""**Measure the unplugged charger before printing.** {evidence} Check the length, width and thickness in that order. The seat and straps provide {d['clear_length']:g} × {d['clear_width']:g} × {d['clear_height']:g} mm of space.

The {w:g} × {h:g} mm base takes two matching straps and four M3 × {d['screw_length']} mm screws. Keep this set together. The four support fixings are spaced {pitch} mm apart."""
    parts = []
    for piece in d["printed_pieces"]:
        leaf = f"part_{piece['index']}"
        parts.append(f"| [{piece['name']}]({leaf}/README.md) | 1 | [STL]({leaf}/3dpr.stl) · [SCAD]({leaf}/3dpr.scad) | {piece['note']} |")
    supply = []
    for item in d["hardware"].values():
        supply.append(f"- {item['quantity']} × [{item['name']}]({item['identity_source']})")
    steps = []
    for i,step in enumerate(d["steps"],1):
        steps.append(f"""### {i}. {step['title']}

{step['action']}

[<img src="assembly/cards/step_{i:02d}.png" width="510" alt="{step['title']}">](assembly/cards/step_{i:02d}.png)""")
    guide = "\n\n".join(steps)
    supplied = "\n".join(supply)
    rows = "\n".join(parts)
    checks = "\n".join("- "+line for line in d["details"][2:])
    mounting = f"""## Support and fit

[Full-size A4 mounting template](mounting_template.pdf) · [Preview](mounting_template.png)

The four corner countersinks are on {pitch} mm centres. Print the PDF at 100% and measure the 50 mm bar. The crosshairs locate holes in the support. The M3 screws and nuts only join the straps to the base.

{checks}

Install any support screws before placing the charger. Leave the ports and the power connector clear. The case drawing is a simplified envelope with illustrative port positions. Check the real plugs and cables before committing to a location."""
    write_text(folder/"README.md",f"""# {d['title']}

[Project](../../readme.md) · [Assembly PDF](assembly/assembly_instructions.pdf) · [Save offline viewer]({link}) · [Inventory](assembly/parts.csv)

{summary}

![Assembled and exploded views](3dpr_presentation.png)

## Parts

[Complete print STL](3dpr.stl) · [P1S project](working.3mf) · [Plate index](plates.yaml) · [Print layout SCAD](3dpr.scad) · [Fitted SCAD](assembly.scad)

[<img src="print_layout.png" alt="Bed orientation" width="420">](print_layout.png)

Print the complete layout once or use these individual files. The straps are identical. The numbered folders identify their installed positions. The P1S project uses one PLA slot with a 0.4 mm nozzle and 0.2 mm layers. The guide uses teal to distinguish the straps. Inspect the bridge layers above the hex pockets and screw heads in your slicer.

| Print | Quantity | Download | Orientation |
| --- | ---: | --- | --- |
{rows}

### Supply separately

{supplied}

Measure socket screws under the head. The reference head is 5.5 mm across and 3 mm high. The nuts are 5.5 mm across flats and 2.4 mm thick. Check that the screws finish flush underneath the base.

{mounting}

## Assembly

{guide}

{NOTICE}

[Source and build notes](README_AI.md) · [Piece records](pieces.json) · [Label](label_oomp.svg)
""")
    write_text(folder/"ASSEMBLY.md",f"""# {model} assembly

[Print files](README.md#parts) · [PDF](assembly/assembly_instructions.pdf) · [Download viewer]({link})

{supplied}

{mounting}

{guide}

{NOTICE}
""")
    write_text(folder/"README_AI.md",f"""# {model} source

Edit the [holder definition](../../config/part_details/{folder.name}/working.yaml). Keep the three physical piece numbers stable. Run the [complete build](../../README_AI.md) after changing dimensions, hardware or instructions.

[Source record](../../parts_source/{folder.name}/working.yaml) · [Part data](working.yaml) · [Digital checks](verification.json)
""")
    nav = ROOT/"navigation_oobb"
    leaf = nav/folder.name
    leaf.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(folder/"3dpr.stl",leaf/"3dpr.stl")
    write_text(leaf/"README.md",f"# {model}\n\n[Print the set](3dpr.stl) · [Assembly and individual parts](../../{rel}/README.md)\n")


def main(**kwargs):
    items = records(ROOT,kwargs.get("filter",""))
    for folder,p in items:
        publish(folder,p)
    if kwargs.get("filter"):
        return
    nav = []
    overview = []
    for n,(folder,p) in enumerate(items,1):
        d = p["oobb_details"]
        rel = folder.relative_to(ROOT).as_posix()
        model = d["model"]
        nav.append(f"- [{model}]({folder.name}/README.md)")
        pitch = f"{2*d['mount_x']:g} × {2*d['mount_y']:g}"
        link = f"{URL}/raw/main/{rel}/assembly/assembly_instructions.html"
        overview.append(f"""## Plate {n} · {model}

{d['note']} Mounting centres measure **{pitch} mm**.

[![{model} assembled and exploded]({rel}/3dpr_presentation.png)]({rel}/README.md)

[Parts and steps]({rel}/README.md) · [Print layout]({rel}/3dpr.stl) · [P1S project]({rel}/working.3mf) · [Assembly PDF]({rel}/assembly/assembly_instructions.pdf) · [Offline viewer]({link}) · [Parts CSV]({rel}/assembly/parts.csv) · [Mounting template]({rel}/mounting_template.pdf)""")
    write_text(ROOT/"navigation_oobb/README.md","# OOBB charger holders\n\n"+"\n".join(nav))
    manual,project = (p["oobb_details"] for folder,p in items)
    assert manual["manual_size"] and not project["manual_size"]
    guide = manual["hardware"]["charger"]["identity_source"]
    panels = "\n\n".join(overview)
    write_text(ROOT/"readme.md",f"""# RAVPower RP-PC024 four-port USB charger holder

**Measure the unplugged charger before choosing a plate.** The [RAVPower guide]({guide}) and the [original project](scad.py) give different dimensions. Measure along the long side, across the USB face and then through the thickness. Use the mounting template to check the outline and thickness at actual size. If neither row matches, check the design before printing.

| Case, length × width × thickness | Plate | M3 socket screws | Source |
| --- | --- | --- | --- |
| 90 × 59 × 25 mm | 1 | 4 × 25 mm | [RP-PC024 guide]({guide}) |
| 91.5 × 59 × 29.5 mm | 2 | 4 × 30 mm | [Original project dimensions](working_manual.yaml) |

[Both plates in Bambu Studio](output/main/working.3mf) · [Print settings](output/main/README.md) · [OOBB navigation](navigation_oobb/README.md)

Print one set. Each needs its own base, two matching straps, four screws of the listed length and four M3 nuts. Keep the parts for each size together. The straps differ in height and screw recess depth. Supply separate flush fixings to suit the mounting surface.

{panels}

## Before mounting

Print the A4 template at actual size. Verify the 50 mm bar and compare the crosshairs with the printed plate. The four mounting holes retain the original 105 × 45 mm spacing. The strap fasteners have moved outwards to clear the case. The new base and straps must be used together.

Test the fit with all cables disconnected. Leave the charger intact. Check that it sits flat, stays in place and leaves the USB ports, power socket and any vents clear. Check plug access and cable bends on the actual unit. Follow the charger manufacturer's instructions.

[Build and measurement notes](README_AI.md) · [Archived files](scad_output/) · [OOBB conventions](https://github.com/oomlout/oomlout_oobb_version_5)

{NOTICE}
""")


if __name__=="__main__":
    main()
