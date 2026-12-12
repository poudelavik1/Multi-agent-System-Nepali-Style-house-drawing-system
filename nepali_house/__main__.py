"""python -m nepali_house examples/south_facing_mixed.yaml -o out"""
import argparse
import sys
from pathlib import Path

from .orchestrator import BriefError, Orchestrator, load_brief
from .report import write_report, render_png


def main(argv=None):
    ap = argparse.ArgumentParser(description="Multi-agent Nepali house plan generator")
    ap.add_argument("brief", help="brief YAML file (or a .txt description with --llm)")
    ap.add_argument("-o", "--out", default="out")
    ap.add_argument("--llm", action="store_true", help="parse a free-text brief with Claude (needs ANTHROPIC_API_KEY)")
    ap.add_argument("--png", action="store_true", help="also render PNG previews")
    a = ap.parse_args(argv)
    if a.llm:
        from .agents.brief_llm import BriefAgent
        brief = BriefAgent().run(Path(a.brief).read_text(encoding="utf-8"))
    else:
        try:
            brief = load_brief(a.brief)
        except BriefError as ex:
            print(ex)
            return 1
    orch = Orchestrator(brief)
    b = orch.run()
    for line in b.log:
        print(line)
    rep = write_report(b, orch, a.out)
    if orch.changes:
        print("\nChanges made to fit your plot:\n" + "\n".join(f"  - {m}" for m in orch.changes))
    if not b.rooms or b.buildable is None or any(r.rect is None for r in b.rooms):
        print(f"\nNo valid layout yet - nothing drawn. What you can change:\n"
              + "\n".join(f"  - {m}" for m in orch.advice(b)) + f"\nFull details: {rep}")
        return 1
    dxf = orch.draw(b, a.out)
    if dxf.with_suffix(".e2k").exists():
        print(f"ETABS model: {dxf.with_suffix('.e2k')}")
    if b.errors():
        print("\nDrawn, but some rules are not met. What you can change:\n"
              + "\n".join(f"  - {m}" for m in orch.advice(b)))
    print(f"\nDXF: {dxf}\nReport: {rep}")
    if a.png:
        for p in render_png(dxf, a.out):
            print(f"PNG: {p}")
    return 1 if b.errors() else 0


if __name__ == "__main__":
    sys.exit(main())
