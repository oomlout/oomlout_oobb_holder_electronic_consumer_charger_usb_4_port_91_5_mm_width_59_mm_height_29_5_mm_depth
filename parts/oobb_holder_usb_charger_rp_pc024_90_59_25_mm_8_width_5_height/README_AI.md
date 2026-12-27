# RP-PC024 / 25 mm source

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_holder_usb_charger_rp_pc024_90_59_25_mm_8_width_5_height/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_holder_usb_charger_rp_pc024_90_59_25_mm_8_width_5_height/working.yaml) · [Project workflow](../../README_AI.md)

Full ID `oobb_holder_usb_charger_rp_pc024_90_59_25_mm_8_width_5_height`

Input | Value
---|---
`model` | `RP-PC024 / 25 mm`
`device_mm` | `[90, 59, 25]`
`port_count` | `4`
`width` | `8`
`height` | `5`
`depth` | `32`
`base_depth` | `5`
`strap_width` | `14`
`clear_width` | `59.5`
`clear_height` | `25.5`
`corner_radius` | `5`
`mount_y` | `22.5`
`screw_length` | `25`
`nut_depth` | `2.5`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_holder_usb_charger_rp_pc024_90_59_25_mm_8_width_5_height"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = ['3dpr.scad', 'part_1/3dpr.scad', 'part_2/3dpr.scad', 'part_3/3dpr.scad']
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

To rebuild from the editable definition, run `python action_make_all.py --filter oobb_holder_usb_charger_rp_pc024_90_59_25_mm_8_width_5_height` from the repository root. This updates published files and can also refresh shared indexes.

**Check the result** — Check the selected seat depth, strap gap and clearance for both the power inlet and all four USB plugs. Leave ventilation space. Measure the height at the thickest point. The 25 mm and 29.5 mm cases have different clearances.

[Layout SCAD](3dpr.scad) · [Layout STL](3dpr.stl) · [Printer project](working.3mf) · [Plate assignments](plates.yaml) · [Assembly PDF](assembly/assembly_instructions.pdf) · [First of 3 indexed pieces](part_1/)
<!-- workshop:end -->

Edit the [holder definition](../../config/part_details/oobb_holder_usb_charger_rp_pc024_90_59_25_mm_8_width_5_height/working.yaml). Keep the three physical piece numbers stable. Run the [complete build](../../README_AI.md) after changing dimensions, hardware or instructions.

[Source record](../../parts_source/oobb_holder_usb_charger_rp_pc024_90_59_25_mm_8_width_5_height/working.yaml) · [Part data](working.yaml) · [Digital checks](verification.json)
