"""Load an editable charger holder and its indexed parts."""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent
URL = "https://github.com/oomlout/oomlout_oobb_holder_electronic_consumer_charger_usb_4_port_91_5_mm_width_59_mm_height_29_5_mm_depth"


def identity(d):
    return "_".join(d["taxonomy"])


def title(d):
    return d["title"]


def definitions(**kwargs):
    kwargs.setdefault("root", ROOT)
    kwargs.setdefault("filter", "")
    parts = []
    for file in sorted((Path(kwargs["root"])/"config/part_details").glob("*/working.yaml")):
        if kwargs["filter"] not in file.parent.name:
            continue
        d = yaml.safe_load(file.read_bytes())
        if identity(d) != file.parent.name:
            raise ValueError(file)
        opening = [d["clear_length"],d["clear_width"],d["clear_height"]]
        if any(a >= b for a,b in zip(d["device_mm"],opening,strict=True)):
            raise ValueError("No case clearance")
        if d["depth"]-d["seat_z"]-d["clear_height"] < 3:
            raise ValueError("Insufficient strap thickness")
        if d["join_y"] - 3.25 <= d["clear_width"]/2 or d["join_y"]+3.25 >= (15*d["height"]-1)/2:
            raise ValueError("Bridge cuts intersect case or outer edge")
        if not d["seat_z"] < d["base_depth"] < d["screw_length"] < d["depth"] - 3:
            raise ValueError("Invalid support or fastener dimensions")
        for i,(role,piece) in enumerate(zip(("base","usb","power"), d["printed_pieces"], strict=True),1):
            if (piece["role"],piece["index"],piece["quantity"],piece["source"]) != (role,i,1,f"part_{i}/3dpr"):
                raise ValueError(piece)
            if role not in d["steps"][piece["step"]-1]["add"]:
                raise ValueError("Piece introduced in wrong step")
        d.update(oobb_type="charger_holder",run_scad=True,run_solidcraft=False)
        part = dict(name="charger_holder",oobb_details=d)
        for i,token in enumerate(d["taxonomy"],1):
            part[f"taxonomy_{i}"] = token
        parts.append(part)
    if not parts:
        raise ValueError("No matching holder")
    return parts


def main(**kwargs):
    return definitions(**kwargs)
