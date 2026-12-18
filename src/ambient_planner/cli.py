
import json, sys
from . import __version__
from .core import demo, plan, grafico_svg
from .server import serve
def show(r):
    print(f"ARA 2074 — Ambient Computing Planner (demo, {r['reference_date']})")
    for s in r["sensors"]:
        print(f"- {s['name']:<18} {s['room']:<8} {s['kind']:<11} consent={s['consent']:<8} risk={s['risk']:.1f} ({s['band']})")
    print(f"{len(r['sensors'])} sensors · overall risk {r['overall_risk']:.1f} ({r['band']}) · consent {r['consent_coverage']:.1f}% · local {r['local_share']:.1f}%")
    for rec in r["recommendations"]: print(f"  ! {rec['code']}: {rec['sensor']}")
def main(argv=None):
    a=list(sys.argv[1:] if argv is None else argv)
    if not a or a[0] in ("-h","--help"):
        print("Usage: ara2074 demo | plan <file.json> | grafico [out.svg] | serve | --version"); return 0
    if a[0]=="--version": print(f"ara2074 {__version__}"); return 0
    if a[0]=="demo": show(demo()); return 0
    if a[0]=="plan":
        if len(a)<2: print("plan needs a JSON file",file=sys.stderr); return 2
        with open(a[1],encoding="utf-8") as f: show(plan(json.load(f)))
        return 0
    if a[0]=="grafico":
        out=a[1] if len(a)>1 else "assets/grafico.svg"
        open(out,"w",encoding="utf-8").write(grafico_svg()); print(out); return 0
    if a[0]=="serve": serve(); return 0
    print(f"unknown command: {a[0]}",file=sys.stderr); return 2
