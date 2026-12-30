"""Review exports for RESOWares Sturnus v0.1. Requires KiCad 10 and Python 3.9+."""
import csv
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
STEM = "RESOWares-Sturnus"
BOARD = Path("design") / (STEM + ".kicad_pcb")
SCH = BOARD.with_suffix(".kicad_sch")


def kicad(*args):
    subprocess.run(["kicad-cli", *args], cwd=ROOT, check=True)


def verify_fit():
    """Cross-check actual KiCad placement and model bounds. Dimensions in mm."""
    parts = {}
    source = (ROOT / BOARD).read_text()
    board = source.split('\n\t(footprint "')[1:]
    footprints = {re.search(r'\(property "Reference" "([^"]+)"', fp)[1]: fp for fp in board}
    with (ROOT / "assembly/parts.csv").open(newline="") as file:
        rows = list(csv.reader(file))[1:]
    assert len(rows) == len(footprints) == 69
    for ref, val, fp, x, y, angle in rows:
        record = footprints[ref]
        loc = re.search(r'\(at ([\d.]+) ([\d.]+)(?: ([-\d.]+))?\)', record)
        r = parts[ref] = {
            "Val": re.search(r'\(property "Value" "([^"]+)"', record)[1],
            "Package": record.split('"', 1)[0].split(":")[-1],
            "PosX": float(loc[1]), "PosY": -float(loc[2]), "Rot": float(loc[3] or 0)
        }
        assert r["Val"] == val and fp.split(":")[-1] == r["Package"], ref
        assert abs(float(r["PosX"]) - 100 - float(x)) < 0.0001, ref
        assert abs(-float(r["PosY"]) - 70 - float(y)) < 0.0001, ref
        assert abs(float(r["Rot"]) - float(angle)) < 0.0001, ref
    j5 = footprints["J5"]
    nets = re.findall(r'\(pad "[1-4]" thru_hole.*?\(net "([^"]+)"', j5, re.S)
    assert nets == ["GND", "OLED_3V3", "SCL", "SDA"]
    pad_centres = re.findall(r'\(pad "[1-4]" thru_hole \w+\s+\(at 0 ([0-9.]+) 90\)', j5)
    assert list(map(float, pad_centres)) == [0, 2.54, 5.08, 7.62]
    x0 = float(parts["J5"]["PosX"]) - 100
    y0 = -float(parts["J5"]["PosY"]) - 70
    lines = ["Sturnus v0.1   |   Component-side coordinates in mm from upper left",
             "69 placement datums match assembly/parts.csv",
             "J5   |   GND, OLED_3V3, SCL, SDA   |   2.54 pitch"]
    buttons = []
    for n in range(2, 6):
        sw = parts["SW" + str(n)]
        assert sw["Package"] == "SW_PUSH_6mm_H7.3mm" and float(sw["Rot"]) == 0
        x = float(sw["PosX"]) - 100 + 3.25
        y = -float(sw["PosY"]) - 70 + 2.25
        buttons.append((x, y))
        lines.append(f"SW{n}  |   {sw['Val']:5s}   |   centre {x:.2f}, {y:.2f}")
        assert abs(x - (22.5 + (n-2)*15)) < 0.001 and abs(y-62.25) < 0.001
    for mod in ("096", "130"):
        name = f"OLED-{mod}.wrl"
        assert name in j5
        # First solid is the module PCB, with VRML units of 2.54 mm.
        body = (ROOT / "design/3D" / name).read_text().split("point [", 1)[1].split("]")[0]
        xyz = [list(map(float, v.split())) for v in body.split(",") if v.strip()]
        xs = [x0 + x*2.54 for x, _, _ in xyz]
        ys = [y0 - y*2.54 for _, y, _ in xyz]
        z = min(q[2]*2.54 for q in xyz)
        gap = min(y - 3 - max(ys) for x, y in buttons if min(xs)-3 < x < max(xs)+3)
        lines.extend([name, f"  X {min(xs):.2f} to {max(xs):.2f}   |   Y {min(ys):.2f} to {max(ys):.2f}",
                      f"  Board underside {z:.2f} above main PCB   |   Gap to switch bodies {gap:.2f}"])
        assert abs(gap - {"096": 8.55, "130": 2.75}[mod]) < 0.001
        assert min(ys) > 22.72 and z > 10
    lines.extend(["Nominal outline comparison only. Check the actual display, pin height,",
                  "protruding parts, keycaps and enclosure on a physical assembly."])
    (ROOT / "verification/display-fit.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


def check():
    (ROOT / "verification").mkdir(exist_ok=True)
    kicad("sch", "erc", "--exit-code-violations", "-o", "verification/erc.rpt", SCH)
    for flags, filename in [([], "drc-saved.rpt"), (["--refill-zones"], "drc.rpt")]:
        kicad("pcb", "drc", "--exit-code-violations", "--schematic-parity", *flags,
              "-o", "verification/" + filename, BOARD)
    verify_fit()


def previews():
    folder = ROOT / "docs/renders"
    folder.mkdir(exist_ok=True, parents=True)
    def render(name, pcb, *args, zoom="1.10"):
        kicad("pcb", "render", "--width", "1560", "--height", "1060", "--zoom", zoom,
              "--use-board-stackup-colors", *args, "-o", folder / (name+".png"), pcb)
    render("oled-130", BOARD)
    render("rear", BOARD, "--side", "bottom")
    render("assembly", BOARD, "--rotate", "324,0,338", "--quality", "high", "--floor", zoom="0.92")
    # Work on temporary copies only. Resolve the project-relative 3D models there.
    text = (ROOT / BOARD).read_text().replace("${KIPRJMOD}", (ROOT / BOARD).parent.as_posix())
    with tempfile.TemporaryDirectory() as temp:
        pcb = Path(temp) / BOARD.name
        big, small = '3D/OLED-130.wrl"', '3D/OLED-096.wrl"'
        assert big in text and small in text
        pcb.write_text(text.replace(big, '3D/ALT.wrl"').replace(small, big).replace('3D/ALT.wrl"', small))
        render("oled-096", pcb)
        pcb.write_text(re.sub(r'\(model "[^"]+/3D/(?:XIAO|OLED-130)\.wrl"', r'\g<0> (hide yes)', text))
        render("sockets", pcb)


def exports():
    fab = Path("manufacturing/native")
    assy = Path("assembly/native")
    for d in (fab, assy):
        (ROOT / d).mkdir(parents=True, exist_ok=True)
    kicad("sch", "export", "pdf", "--exclude-drawing-sheet", "--exclude-pdf-property-popups",
          "-o", assy / "Schematic.pdf", SCH)
    kicad("sch", "export", "bom", "--group-by", "Value,Footprint,DNP", "-o", assy / "BOM.csv", SCH)
    kicad("pcb", "export", "pos", "--format", "csv", "--units", "mm", "--exclude-dnp",
          "--smd-only", "-o", assy / "Placement.csv", BOARD)
    kicad("pcb", "export", "gerbers", "--check-zones", "--subtract-soldermask", "-l",
          "F.Cu,In1.Cu,In2.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,Edge.Cuts", "-o", fab, BOARD)
    kicad("pcb", "export", "drill", "--excellon-separate-th", "-o", fab, BOARD)
    kicad("pcb", "export", "gerbers", "-l", "F.Paste", "-o", assy, BOARD)
    (ROOT / assy / (STEM + "-job.gbrjob")).unlink(missing_ok=True)


if __name__ == "__main__":
    {"check": check, "exports": exports, "previews": previews}[sys.argv[1]]()
