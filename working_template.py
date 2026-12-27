"""One-to-one bench check for the printed base and support fixing centres."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
import fitz

from catalogue import ROOT, records


def draw(folder,d):
    target = folder/"mounting_template.pdf"
    pdf = Canvas(str(target),pagesize=A4,invariant=1)
    pdf.setTitle(d["title"]+" | Mounting template")
    pdf.scale(mm,mm)
    ink,teal,muted,pale = ("#132E31","#006E71","#536569","#E4F3F1")
    def text(x,y,value,size=10,colour=ink,bold=False,centre=False):
        pdf.setFillColor(HexColor(colour))
        pdf.setFont("Helvetica-Bold" if bold else "Helvetica",size/mm)
        (pdf.drawCentredString if centre else pdf.drawString)(x,y,value)
    def stroke(colour=ink,weight=.28):
        pdf.setLineWidth(weight)
        pdf.setStrokeColor(HexColor(colour))

    w,h = d["width"]*15-1,d["height"]*15-1
    x,y = d["mount_x"],d["mount_y"]
    stroke(teal,1)
    pdf.line(17,279,193,279)
    text(17,270,"OOBB    /    USB CHARGER HOLDER",9,teal,True)
    text(168,270,"A4    /    1 : 1",9,teal,True)
    text(17,254,d["model"],23,ink,True)
    text(17,244,"Support fixing centres",14,ink,True)
    text(17,234,"Print at actual size (100%). Disable scaling and check the 50 mm bar before marking.")
    text(17,227,"Align the paper with the printed base. Mark only the four crosshairs on the support.")
    pdf.saveState()
    pdf.translate(105,155)
    stroke(ink,.4)
    pdf.roundRect(-w/2,-h/2,w,h,d["corner_radius"],stroke=1,fill=0)
    for piece in d["printed_pieces"][1:]:
        offset = piece["x"]
        pdf.setFillColor(HexColor(pale))
        pdf.rect(offset-d["strap_width"]/2,-h/2+.3,d["strap_width"],h-.6,fill=1,stroke=0)
        pdf.saveState()
        pdf.translate(offset,0)
        pdf.rotate(90)
        text(0,-1,piece["name"].upper()+"   /   X = "+f"{offset:+g} mm",8,teal,True,True)
        pdf.restoreState()
        for v in [-d["join_y"],d["join_y"]]:
            stroke(teal,.22)
            pdf.circle(offset,v,d["bore_radius"],stroke=1,fill=0)
    stroke(teal,.32)
    pdf.rect(-d["clear_length"]/2,-d["clear_width"]/2,d["clear_length"],d["clear_width"],stroke=1,fill=0)
    length,width,height=d["device_mm"]
    stroke(ink,.16)
    pdf.rect(-length/2,-width/2,length,width,stroke=1,fill=0)
    text(0,4,"CASE",8,ink,True,True)
    text(0,-2,f"{length:g} x {width:g} mm",10,ink,True,True)
    text(0,-8,f"{height:g} mm thick",9,teal,True,True)
    for u in [-x,x]:
        stroke(muted,.22)
        for offset in d["auxiliary_rows"]:
            pdf.circle(u,offset,3.25,stroke=1,fill=0)
        for offset in d.get("small_rows",[]):
            pdf.circle(u,offset,1.8,stroke=1,fill=0)
        for v in [-y,y]:
            stroke(ink,.42)
            pdf.circle(u,v,2.125,stroke=1,fill=0)
            stroke(ink,.25)
            pdf.line(u-4.5,v,u+4.5,v)
            pdf.line(u,v-3.6,u,v+3.6)
    stroke(muted,.2)
    top = h/2+8
    for u in [-x,x]:
        pdf.line(u,h/2+2,u,top+2)
    pdf.line(-x,top,x,top)
    text(0,top+2,f"{2*x:g} mm",9,ink,True,True)
    for v in [-y,y]:
        pdf.line(w/2+1,v,w/2+8,v)
    pdf.line(w/2+6,-y,w/2+6,y)
    pdf.saveState()
    pdf.translate(w/2+11,0)
    pdf.rotate(90)
    text(0,0,f"{2*y:g} mm",9,ink,True,True)
    pdf.restoreState()
    text(-40,-h/2-6,"POWER END",8,teal,True,True)
    text(40,-h/2-6,"USB END",8,teal,True,True)
    pdf.restoreState()
    stroke(teal,.35)
    pdf.rect(167,47,10,height,stroke=1,fill=0)
    text(172,50+height,f"{height:g} mm",10,teal,True,True)
    text(172,42,"THICKNESS",8,ink,True,True)
    text(17,95,"Case outline in black   /   Pocket in teal   /   Compare thickness with the bar at lower right.",10,teal,True)
    text(17,83,"Position checks",13,ink,True)
    text(17,73,f"Base outline   {w:g} x {h:g} mm     /     Mounting pitch   {2*x:g} x {2*y:g} mm     /     Strap pitch   {d['printed_pieces'][1]['x']-d['printed_pieces'][2]['x']:g} mm")
    text(17,65,"View from above. The base centre is the origin. USB ports face right.")
    text(17,57,"Check plug access. Choose support fixings for your surface.")
    text(17,49,"This drawing locates the holder on its support. Leave the charger case intact.")
    stroke(ink,.42)
    pdf.line(17,31,67,31)
    for u in (17,67):
        pdf.line(u,29,u,33)
    text(42,24,"50 mm",9,ink,True,True)
    text(102,30,"Measure between the end ticks.",10,teal,True)
    pdf.showPage()
    pdf.save()
    with fitz.open(target) as book:
        book[0].get_pixmap(matrix=fitz.Matrix(1.4,1.4),alpha=False).save(folder/"mounting_template.png")


def main(**kwargs):
    for folder,p in records(ROOT,kwargs.get("filter","")):
        draw(folder,p["oobb_details"])


if __name__=="__main__":
    main()
