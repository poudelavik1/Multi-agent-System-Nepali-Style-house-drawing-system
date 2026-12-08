"""Render a window of a DXF to PNG.

python tools/preview.py out/house.dxf out/house_gf.png --window -3 17 -2 19
(window = xmin xmax ymin ymax in drawing units, metres for this project)
"""
import argparse

import ezdxf
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from ezdxf.addons.drawing import Frontend, RenderContext
from ezdxf.addons.drawing.config import BackgroundPolicy, ColorPolicy, Configuration
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dxf")
    ap.add_argument("png")
    ap.add_argument("--window", nargs=4, type=float, metavar=("XMIN", "XMAX", "YMIN", "YMAX"))
    a = ap.parse_args()
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))   # project folder, for nepali_house
    from nepali_house.report import readable_fonts
    doc = readable_fonts(ezdxf.readfile(a.dxf))
    if a.window:
        x0, x1, y0, y1 = a.window
    else:
        from ezdxf import bbox
        e = bbox.extents(doc.modelspace())
        x0, y0, x1, y1 = e.extmin.x, e.extmin.y, e.extmax.x, e.extmax.y
    fig = plt.figure(figsize=(12, 12 * (y1 - y0) / (x1 - x0)), dpi=110)
    ax = fig.add_axes([0, 0, 1, 1])
    cfg = Configuration(background_policy=BackgroundPolicy.WHITE, color_policy=ColorPolicy.BLACK)
    Frontend(RenderContext(doc), MatplotlibBackend(ax), config=cfg).draw_layout(doc.modelspace(), finalize=False)
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(a.png, facecolor="white")


if __name__ == "__main__":
    main()
