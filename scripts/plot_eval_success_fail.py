"""Plot one successful and one failed evaluation trajectory overlaid on the same layout
for each of the three environments (walls, suspended 3D clutter, vertical pillars) in
2D xy (top) and zx (side) views, matching figstyle.py / plot_episodes_planar.py.
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

UUV_SCRIPTS = "/cluster/home/balinbb/uuv-sim/uuv-rl-env-r30-appo-priv-fixes/scripts"
UUV_SRC = "/cluster/home/balinbb/uuv-sim/uuv-rl-env-r30-appo-priv-fixes/src"
sys.path.insert(0, UUV_SRC)
sys.path.insert(0, UUV_SCRIPTS)

import figstyle as fs  # noqa: E402
import plot_episodes_planar as pep  # noqa: E402
import plot_scenes_batch2 as psb  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

REC_ROOT = "/cluster/home/balinbb/uuv-sim/uuv-rl-env-b2-renders/experiments/eval/b2_render_final256"
OUT_DIR = "/cluster/home/balinbb/ntnu-semester-project/figures/eval_success_fail"

# scene_key -> (scene_name, succ_tag, fail_tag, layout_idx, views)
SELECTED = {
    "walls": (
        "walls_3d_deep",
        "B2_wal_soncam_s0_final_final256_26470826",
        "B2_wal_soncam_s0_best_final256_26462920",
        12,
        ("top", "side"),
    ),
    "floating": (
        "floating_3d",
        "B2_flt_soncam_d8_s0_final_final256_26470827",
        "B2_flt_soncam_d8_s0_best_final256_26462921",
        54,
        ("top", "side"),
    ),
    "pillars": (
        "pillars_2d",
        "B2_pil_son_s0_final_final256_26470828",
        "B2_pil_son_s0_best_final256_26462922",
        141,
        ("top", "side"),
    ),
}


def load_ep(tag: str, idx: int):
    path = os.path.join(REC_ROOT, tag, "none", "episodes", f"layout_{idx:03d}.npz")
    ep = dict(np.load(path))
    row = json.loads(str(ep["row"]))
    return ep, row


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    fs.apply()
    for key, (scene_name, succ_tag, fail_tag, idx, views) in SELECTED.items():
        ep_s, row_s = load_ep(succ_tag, idx)
        ep_f, row_f = load_ep(fail_tag, idx)
        assert row_s["reason"] == "success", f"{key} succ_tag not success: {row_s['reason']}"
        assert row_f["reason"] != "success", f"{key} fail_tag is success"
        es, scene, lay = psb._load(scene_name, idx)
        pos_s = ep_s["pos"]
        pos_f = ep_f["pos"]
        for view in views:
            fig, ax, k = pep.panel(scene_name, idx, es, scene, lay, view)
            # Failed trace (dashed) + collision marker
            ax.plot(
                pos_f[:, 0], pos_f[:, k],
                color=fs.INK2, lw=fs.STROKE_SERIES, ls=(0, (3, 1.5)),
                zorder=5, solid_capstyle="round",
            )
            ax.plot(
                pos_f[-1, 0], pos_f[-1, k],
                marker="x", ms=5.5, mew=1.4, color=fs.INK, ls="none", zorder=9,
            )
            # Successful trace (solid signal blue)
            ax.plot(
                pos_s[:, 0], pos_s[:, k],
                color=fs.SIGNAL, lw=fs.STROKE_SIGNAL,
                zorder=6, solid_capstyle="round",
            )
            pep.markers(ax, es, idx, k)
            fs.save_panel(fig, OUT_DIR, f"{key}_{view}")
        print(
            f"{key} layout {idx:03d}: success={row_s['step']} steps, "
            f"fail={row_f['reason']} at {row_f['step']} steps"
        )

    handles = [
        Line2D([], [], color=fs.SIGNAL, lw=fs.STROKE_SIGNAL, label="Successful run"),
        Line2D([], [], color=fs.INK2, lw=fs.STROKE_SERIES, ls=(0, (3, 1.5)), label="Failed run"),
        Line2D([], [], ls="none", marker="x", ms=5.5, mew=1.4, color=fs.INK, label="Collision"),
        Line2D([], [], ls="none", marker="o", ms=4.5, mfc=fs.PAPER, mec=fs.INK, label="Start (S)"),
        Line2D([], [], ls="none", marker="o", ms=4.5, mfc=fs.INK, mec=fs.INK, label="Goal (G) or subgoal (1-5)"),
        Patch(facecolor="none", edgecolor=fs.INK3, ls=(0, (4, 3)), lw=fs.STROKE_GRID, label="Allowed region"),
    ]
    fs.legend_panel(OUT_DIR, handles, handlelength=2.2, columnspacing=1.2)


if __name__ == "__main__":
    main()
