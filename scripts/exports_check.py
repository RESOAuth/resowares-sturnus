"""Check the native review files committed for v0.1, without a board editor."""
import csv
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
fab = root / "manufacturing/native"
assembly = root / "assembly/native"
job = json.loads(next(fab.glob("*.gbrjob")).read_text())
specs = job["GeneralSpecs"]
assert specs["LayerNumber"] == 4 and specs["BoardThickness"] == 1.6
assert specs["ProjectId"]["Revision"] == "v0.1"
gerbers = {r["Path"] for r in job["FilesAttributes"]}
assert len(gerbers) == 9
layers = set()
for file in gerbers:
    plot = (fab / file).read_text()
    assert plot.rstrip().endswith("M02*") and "%MOMM*%" in plot
    layers.add(re.search(r"%TF.FileFunction,([^*]+)", plot)[1])
assert layers == {"Copper,L1,Top","Copper,L2,Inr","Copper,L3,Inr","Copper,L4,Bot",
                  "Legend,Top","Legend,Bot","Soldermask,Top","Soldermask,Bot","Profile,NP"}
lines = ["Gerber job   |   4 copper, 2 mask, 2 legend and 1 profile, all metric"]
for kind,n in [("PTH",189),("NPTH",4)]:
    drill = next(fab.glob("*-"+kind+".drl")).read_text()
    assert drill.rstrip().endswith("M30") and "METRIC" in drill
    hits = re.findall(r"^X([0-9.]+)Y(-?[0-9.]+)",drill,re.M)
    assert len(hits) == len(set(hits)) == n
    coords = {(round(float(x)-100,3),round(-float(y)-70,3)) for x,y in hits}
    if kind == "NPTH":
        assert coords == {(10,4),(80,4),(80,64),(13,64)}
    else:
        assert {(x,25) for x in [41.19,43.73,46.27,48.81]} <= coords
        assert {(x,y) for x in [19.25,25.75,34.25,40.75,49.25,55.75,64.25,70.75]
                for y in [60,64.5]} <= coords
    lines.append(f"{kind} drill    |   {n} distinct positions")
with (assembly / "Placement.csv").open(newline="") as f:
    placement = list(csv.DictReader(f))
refs = {r["Ref"] for r in placement}
paste = next(assembly.glob("*.gtp")).read_text()
assert len(refs) == len(placement) == 46
assert set(re.findall(r"%TO.C,([^*]+)\*%", paste)) == refs
assert all(row["Side"] == "top" for row in placement)
lines.append("Top paste    |   All 46 component references match the SMD position file")
lines.append("Review the SMA connectors, orientation and QFN stencil with the assembler.")
(root / "verification/exports.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
