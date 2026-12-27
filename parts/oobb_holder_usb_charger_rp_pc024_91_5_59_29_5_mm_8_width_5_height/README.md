# RP-PC024 holder for 29.5 mm case

<!-- workshop:start -->
[Open assembly guide](https://oomlout.github.io/oomlout_oobb_holder_electronic_consumer_charger_usb_4_port_91_5_mm_width_59_mm_height_29_5_mm_depth/parts/oobb_holder_usb_charger_rp_pc024_91_5_59_29_5_mm_8_width_5_height/assembly/assembly_instructions.html) · [Full assembly guide (PDF)](assembly/assembly_instructions.pdf) · [Print project](working.3mf) · [Print layout](3dpr.stl)

[Recreate this exact design](README_AI.md) · [Project overview](../../readme.md)
<!-- workshop:end -->

[Project](../../readme.md) · [Assembly PDF](assembly/assembly_instructions.pdf) · [Save offline viewer](https://github.com/oomlout/oomlout_oobb_holder_electronic_consumer_charger_usb_4_port_91_5_mm_width_59_mm_height_29_5_mm_depth/raw/main/parts/oobb_holder_usb_charger_rp_pc024_91_5_59_29_5_mm_8_width_5_height/assembly/assembly_instructions.html) · [Inventory](assembly/parts.csv)

**Measure the unplugged charger before printing.** The [original design](https://github.com/oomlout/oomlout_oobb_holder_electronic_consumer_charger_usb_4_port_91_5_mm_width_59_mm_height_29_5_mm_depth/blob/main/scad.py) assumes 91.5 × 59 × 29.5 mm. The RP-PC024 manual describes a thinner case. Check the length, width and thickness in that order. The seat and straps provide 92 × 59.5 × 30 mm of space.

The 119 × 74 mm base takes two matching straps and four M3 × 30 mm screws. Keep this set together. The four support fixings are spaced 105 × 45 mm apart.

![Assembled and exploded views](3dpr_presentation.png)

## Parts

[Complete print STL](3dpr.stl) · [P1S project](working.3mf) · [Plate index](plates.yaml) · [Print layout SCAD](3dpr.scad) · [Fitted SCAD](assembly.scad)

[<img src="print_layout.png" alt="Bed orientation" width="420">](print_layout.png)

Print the complete layout once or use these individual files. The straps are identical. The numbered folders identify their installed positions. The P1S project uses one PLA slot with a 0.4 mm nozzle and 0.2 mm layers. The guide uses teal to distinguish the straps. Inspect the bridge layers above the hex pockets and screw heads in your slicer.

| Print | Quantity | Download | Orientation |
| --- | ---: | --- | --- |
| [Base plate](part_1/README.md) | 1 | [STL](part_1/3dpr.stl) · [SCAD](part_1/3dpr.scad) | Print with hex pockets down and the recessed seat facing up. |
| [USB end strap](part_2/README.md) | 1 | [STL](part_2/3dpr.stl) · [SCAD](part_2/3dpr.scad) | Print feet up with the broad outer face on the bed. Fit at X = +22.5 mm. |
| [Power end strap](part_3/README.md) | 1 | [STL](part_3/3dpr.stl) · [SCAD](part_3/3dpr.scad) | Print feet up. This matches the other strap. Fit at X = -22.5 mm. |

### Supply separately

- 1 × [Charger / 29.5 mm](https://github.com/oomlout/oomlout_oobb_holder_electronic_consumer_charger_usb_4_port_91_5_mm_width_59_mm_height_29_5_mm_depth/blob/main/scad.py)
- 4 × [M3 hex nut](https://github.com/oomlout/oomp_hardware_bolt_version_5/tree/main/parts/hardware_nut_m3)
- 4 × [M3 x 30 mm socket cap](https://github.com/oomlout/oomp_hardware_screw_version_5/tree/main/parts/hardware_screw_socket_cap_hex_head_black_m3_diameter_30_mm_length)

Measure socket screws under the head. The reference head is 5.5 mm across and 3 mm high. The nuts are 5.5 mm across flats and 2.4 mm thick. Check that the screws finish flush underneath the base.

## Support and fit

[Full-size A4 mounting template](mounting_template.pdf) · [Preview](mounting_template.png)

The four corner countersinks are on 105 × 45 mm centres. Print the PDF at 100% and measure the 50 mm bar. The crosshairs locate holes in the support. The M3 screws and nuts only join the straps to the base.

- Keep the charger intact. Check that no fastener touches its case and no cable is trapped.
- Choose flush support fixings for the mounting surface. The M3 screws only attach the straps.

Install any support screws before placing the charger. Leave the ports and the power connector clear. The case drawing is a simplified envelope with illustrative port positions. Check the real plugs and cables before committing to a location.

## Assembly

### 1. Seat the four nuts

Press the four M3 nuts into the hex pockets underneath. Keep them seated and fit any support screws now.

[<img src="assembly/cards/step_01.png" width="510" alt="Seat the four nuts">](assembly/cards/step_01.png)

### 2. Seat the charger

Unplug all cables. Check the case measures 91.5 x 59 x 29.5 mm. Seat it flat with the USB ports facing the right end.

[<img src="assembly/cards/step_02.png" width="510" alt="Seat the charger">](assembly/cards/step_02.png)

### 3. Place both straps

Place the straps over the case. Align their feet with the four bolt holes. Both straps must sit flat without force.

[<img src="assembly/cards/step_03.png" width="510" alt="Place both straps">](assembly/cards/step_03.png)

### 4. Fit the four screws

Start four M3 x 30 mm socket screws. Tighten evenly by hand. Check retention, ventilation and access to both cable ends.

[<img src="assembly/cards/step_04.png" width="510" alt="Fit the four screws">](assembly/cards/step_04.png)

AI-generated CAD illustrations. Physical fit, retention and load capacity remain untested.

[Source and build notes](README_AI.md) · [Piece records](pieces.json) · [Label](label_oomp.svg)
