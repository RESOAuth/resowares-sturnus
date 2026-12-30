"""Make the v0.1 display comparison and mechanical review drawings."""
import re
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.utils import ImageReader
from reportlab.lib.units import mm

root = Path(__file__).resolve().parents[1]
W, H = landscape(A4)
ink, muted, accent, rule = "#142437", "#405767", "#006D61", "#BFCDD1"
teal, blue = "#007969", "#315FBA"


def text(x, y, value, size=10, colour=ink, bold=False, centre=False):
    pdf.setFillColor(HexColor(colour))
    font = "Helvetica-Bold" if bold else "Helvetica"
    pdf.setFont(font, size)
    length = pdf.stringWidth(value, font, size)
    assert x + (length / 2 if centre else length) < W - 16
    (pdf.drawCentredString if centre else pdf.drawString)(x, H-y, value)


def line(x, y, X, Y, colour=rule, width=0.8):
    pdf.setStrokeColor(HexColor(colour))
    pdf.setLineWidth(width)
    pdf.line(x, H-y, X, H-Y)


def page(path, title, subtitle):
    global pdf
    pdf = canvas.Canvas(str(root / path), pagesize=(W,H))
    pdf.setTitle("RESOWares Sturnus v0.1 - " + title)
    pdf.setAuthor("RESOAuth")
    text(32, 30, "RESOWares Sturnus    /    v0.1", 11, accent, True)
    text(676, 30, "PROTOTYPE REVIEW", 10, muted, True)
    line(32, 43, W-32, 43)
    text(32, 74, title, 23, ink, True)
    text(32, 95, subtitle, 11, muted)
    line(32, 544, W-32, 544)
    text(32, 566, "RESOAuth    /    CC BY-SA 4.0", 9.5, muted)
    text(565, 566, "90 × 68 mm    /    Four layers    /    Component side", 9.5, muted)


page("assembly/native/Top.pdf", "Two OLED options, one socket",
     "Fit one 128 × 64 I²C module at J5. The board and key positions are identical in both views.")
for x, suffix, title, dim, gap in [(32,"096","0.96 in   /   SSD1306","27 × 27","8.55"),
                                    (434,"130","1.3 in   /   SH1106","35.4 × 33.5","2.75")]:
    text(x, 129, title, 14, accent, True)
    img = ImageReader(str(root / f"docs/renders/oled-{suffix}.png"))
    w,h = img.getSize()
    pdf.drawImage(img, x-6, H-133-h*388/w, width=388, height=h*388/w, mask="auto")
    text(x, 411, f"{dim} mm module PCB", 11, ink, True)
    text(x, 430, f"{gap} mm from the bottom edge to the switch bodies.", 10, muted)
line(32, 451, W-32, 451)
text(32, 475, "J5   /   2.54 mm pitch", 11, accent, True)
text(32, 495, "GND, 3.3 V, SCL, SDA from left to right. Check polarity", 10)
text(32, 511, "before fitting. Measure TP4 and TP5 with J5 empty.", 10)
text(434, 475, "Before cutting the enclosure", 11, accent, True)
text(434, 495, "Check the header offset, glass, keycaps and socket height", 10)
text(434, 511, "on your parts. Both displays show illustrative readings.", 10)
pdf.save()

page("manufacturing/native/Fabrication.pdf", "Board outline and drill locations",
     "All dimensions in mm. Drill positions come from the Excellon files. Check the profile against Edge.Cuts.")
# Physical 2:1 scale on A4 landscape at 100%.
x0,y0,s = 61,126,mm*2
def point(x,y):
    return x0+x*s, H-y0-y*s

pdf.setStrokeColor(HexColor(ink))
pdf.setLineWidth(1.1)
pdf.roundRect(*point(0,68),90*s,68*s,4*s)
for kind,n in (("PTH",189),("NPTH",4)):
    drills = (root / f"manufacturing/native/RESOWares-Sturnus-{kind}.drl").read_text()
    tools = dict(re.findall(r"^(T\d+)C([.\d]+)",drills,re.M))
    count = 0
    for row in drills.splitlines():
        if row in tools:
            diameter = float(tools[row])
        elif row.startswith("X"):
            x,y = map(float, row[1:].split("Y"))
            pdf.setStrokeColor(HexColor(ink if kind == "NPTH" else muted))
            pdf.setLineWidth(.48)
            pdf.circle(*point(x-100,-y-70),diameter*s/2)
            count += 1
    assert count == n
for x,y,tag in [(10,4,"H1"),(80,4,"H2"),(80,64,"H3"),(13,64,"H4")]:
    text(x0+(x+3)*s,y0+y*s+3,tag,9,muted,True)
text(x0+45*s,118,"90.00",10,ink,True,True)
pdf.saveState()
pdf.translate(47, H-y0-34*s)
pdf.rotate(90)
pdf.setFont("Helvetica-Bold",10)
pdf.drawCentredString(0,0,"68.00")
pdf.restoreState()
for x,y,w,h,c in [(27.3,23,35.4,33.5,teal),(31.5,23.7,27,27,blue)]:
    pdf.setStrokeColor(HexColor(c))
    pdf.setLineWidth(.9)
    pdf.rect(*point(x,y+h),w*s,h*s)
text(x0+45*s,y0+39*s,"0.96 in",10,blue,True,True)
text(x0+45*s,y0+54*s,"1.3 in",10,teal,True,True)
for i in range(4):
    x,y=22.5+i*15,62.25
    pdf.setLineWidth(.5)
    pdf.setStrokeColor(HexColor(muted))
    pdf.rect(*point(x-3,y+3),6*s,6*s)
    text(x0+x*s,y0+y*s+3,f"SW{i+2}",7.8,ink,True,True)
text(61,530,"2:1 on A4 at 100%   /   Display and switch outlines are assembly references only.",9,muted)
rows = [
    (0,"Outline and mounting"),(22,"R4 corners   /   1.60 nominal thickness"),
    (39,"Four Ø2.70 unplated holes for M2.5"),
    (56,"Origin at top left, X right and Y down"),
    (79,"H1   (10, 4)             H2   (80, 4)"),
    (96,"H4   (13, 64)           H3   (80, 64)"),
    (132,"Proposed stack"),
    (154,"L1    35 µm    RF and signals"),(171,"L2    18 µm    Ground plane"),
    (188,"L3    18 µm    Power and controls"),(205,"L4    35 µm    Signals and ground"),
    (228,"0.18 prepreg on either side of a"),
    (245,"1.114 core. White silk over mask."),
    (281,"Before ordering"),(303,"Confirm 50 ohms with the fabricator."),
    (320,"Check the edge-launch SMA fit and"),
    (337,"the nine Ø0.20 holes in the U1 pad."),
    (360,"Review the via fill, paste coverage"),
    (377,"and fine details of the front logo."),
]
for dy,label in rows:
    title=dy in (0,132,281)
    text(600,133+dy,label,12 if title else 10,accent if title else ink,title)
pdf.save()
