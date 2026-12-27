# Rebuilding the RP-PC024 charger holders

Use the [25 mm case definition](config/part_details/oobb_holder_usb_charger_rp_pc024_90_59_25_mm_8_width_5_height/working.yaml) or the [29.5 mm case definition](config/part_details/oobb_holder_usb_charger_rp_pc024_91_5_59_29_5_mm_8_width_5_height/working.yaml). Each lists the base, USB end strap and power end strap separately. Within one set the two straps are interchangeable. Keep the taxonomy and directory aligned and update the measurements and selection table together.

## Build

Use Python 3.12 with the project_base OOMP modules (including `oomp_populate_helper`) available on the import path. Install the packages in [requirements.txt](requirements.txt). The complete check uses OpenSCAD with Manifold, Blender, Bambu Studio and Microsoft Edge through Playwright. Run from the repository root with assertions enabled.

```powershell
python -m pip install -r requirements.txt
python -B action_make_all.py --slice --scad --browser
python -B -m unittest discover -s tests -v
```

`make_all.bat` and `working.py` also start the pipeline. For a single design append `--filter 90_59_25_mm` or `--filter 91_5_59_29_5_mm`. A filtered build only refreshes the selected design. Run the full build again before publishing the combined plate index and root navigation. The default build creates the print projects. The optional flags slice the printer projects, recompile published CAD and exercise the offline viewer. To check existing files without rebuilding, run `python -B working_validate.py --slice --scad`.

1. [Populate](working_populate.py) reads the definition. [OOMP populate](working_oomp_populate.py) creates the source record. [OOMP](working_oomp.py) materialises the full ID and labels.
2. [OpenSCAD](working_scad.py) produces individual solids, the print layout and the installed model. [Print profiles](working_3mf.py) place all three objects on a dedicated P1S plate. [Template generation](working_template.py) draws the four mounting centres at full scale.
3. [Assembly checks](working_fit.py) position the printed pieces, switch and fasteners. [Rendering](working_render.py) uses the shared OOBB studio. [Assembly instructions](working_assembly.py) and [readmes](working_readmes.py) publish the guide, inventory and navigation.
4. [Validation](working_validate.py) checks geometry, print projects, template, documentation and embedded downloads. [Browser checks](working_browser.py) exercise the viewer.



## Choosing the case

The [RAVPower manual](https://www.ravpower.jp/wp-content/uploads/2020/09/JPRP-PC024.pdf) lists a 90 × 59 × 25 mm case. The [project notes](working_manual.yaml) and [previous generator](scad.py) use 91.5 × 59 × 29.5 mm. These are two design inputs. The model number alone cannot establish which plate to use. Confirm the dimensions of the unplugged unit before printing.

The original [8 × 5 CAD](scad_output/holder_8_width_5_height_33_mm_depth/3dpr.scad) specifies a rounded 91.75 × 59.25 × 29.75 mm cutout. The [archived STL](scad_output/holder_8_width_5_height_33_mm_depth/3dpr.stl) has a base and two straps. Its lowest strap faces are 21 mm below the base. The older 8 × 4 draft has no matching print mesh or charger cavity. Both earlier designs remain in the archive.

## Fit changes

The original nut and socket centres at Y = ±32 mm leave 29.25 mm to the nearest face of the 5.5 mm hardware. A rectangular case extends to Y = ±29.5 mm. The old parts therefore risk contact at the top and bottom of the case. The new centres are at Y = ±33.25 mm, leaving 1 mm between the centred case and the hardware. The original countersunk support pattern stays at 105 × 45 mm. Avoid mixing archived and current pieces.

Both new designs have a 3 mm floor, 2 mm seating recess, 3.5 mm strap roof and 0.5 mm total clearance on each axis. The four [M3 × 25 mm screws](https://github.com/oomlout/oomp_hardware_screw_version_5/tree/main/parts/hardware_screw_socket_cap_hex_head_black_m3_diameter_25_mm_length) or [M3 × 30 mm screws](https://github.com/oomlout/oomp_hardware_screw_version_5/tree/main/parts/hardware_screw_socket_cap_hex_head_black_m3_diameter_30_mm_length) mate with four [M3 hex nuts](https://github.com/oomlout/oomp_hardware_bolt_version_5/tree/main/parts/hardware_nut_m3). The short and long screws have separate render files. The fit audit uses the local OOMP display models, checks full nut engagement and excludes the four mating thread pairs from the intersection calculation.

The assembly pictures show schematic connectors. The collision check uses a solid rectangular envelope. Use the A4 case outline and thickness bar at actual size, check the 50 mm scale and compare the printed plate to the template. Verify real cable access, ventilation and retention. The supplied PLA profile has been sliced. Physical fit, strength and thermal performance have not been tested.
