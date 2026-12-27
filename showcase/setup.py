"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_holder_usb_charger_rp_pc024_90_59_25_mm_8_width_5_height"


def arrange(**kwargs):
    bench(299,pad=False)
    for key in ("base","usb","power","charger"):
        shade="black" if key=="base" else "teal" if key in ("front","rear","power","usb") else "dark"
        mesh(ROOT/"build/showcase"/(key+".stl"),shade)
    for i in range(1,5):
        mesh(ROOT/"build/showcase"/f"screw_{i}.stl","black")
        mesh(ROOT/"build/showcase"/f"nut_{i}.stl","steel")
    for y,c in ((-18.75,"white"),(6.25,"black")):
        box("USB shell",c,(51,y,15.5),(14,8,16),1.2)
        cable("USB cable",c,[(57,y,15.5),(69,y,15.5),(97,y-7,3),(211,y+10,2)],2)
    camera(224,(0,0,15),(1.55,-.82,.9))
