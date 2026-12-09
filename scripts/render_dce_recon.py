"""Report version of uuv-rl-env encoder/render_dce.py (Figure: DCE reconstructions).

Shows the encoder used by the pillars and floating-objects policies (dce_D002_b1) on validation
images of its own split (same seed and groups as encoder/train_dce.py), with clean input.
Changes from the original: no segmentation column, no legend, no debug title, report column
titles, rows picked per scene and range. Runs inside the Isaac Sim container with the uuv-rl-env
repo (worktree appo-gru-envs) bound to /work, see scripts/render_figures.slurm:

    python render_dce_recon.py <run dir> <out.png> [val sample numbers or keys "<shard>.npz:<i>"...]
"""
import os
import sys

import matplotlib
import numpy as np
import torch
from omegaconf import OmegaConf

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, "/work/encoder")  # import the encoder from the repo
from dce import DCE  # noqa: E402
from train_dce import SCENES, load_dataset, split  # noqa: E402

SCENE_NAME = {"pillars_2d": "pillars", "floating_3d": "floating objects", "walls_3d": "walls"}


def main():
    run_dir, out = sys.argv[1], sys.argv[2]
    args = sys.argv[3:]
    cfg = OmegaConf.load(os.path.join(run_dir, "config.yaml"))
    x, y, group, meta = load_dataset(cfg.data.path, cfg.data, 1)
    _, val_idx = split(group, cfg.data.val_fraction, cfg.seed)  # the run's own split
    val_idx = val_idx.numpy()
    keys, scene = meta["key"], meta["scene"].numpy()
    mr = float(cfg.data.max_range)

    pos = {int(i): k for k, i in enumerate(val_idx)}
    row = {k: i for i, k in enumerate(keys)}
    picks = [pos[row[a]] if ":" in a else int(a) for a in args]
    if not picks:
        rng = np.random.default_rng(1)
        R = x[val_idx, 0].float().numpy() * mr
        rmin, free = R.min((1, 2)), (R >= mr * 0.99).mean((1, 2))
        sc = scene[val_idx]
        pil, flt = sc == SCENES.index("pillars_2d"), sc == SCENES.index("floating_3d")
        kinds = [pil & (rmin > 0.4) & (rmin < 1.0),
                 pil & (rmin > 2.0) & (rmin < 4.0),
                 flt & (rmin > 0.4) & (rmin < 1.0),
                 flt & (rmin > 1.5) & (rmin < 3.0) & (free < 0.5),
                 flt & (rmin > 3.0) & (free > 0.3),
                 pil & (free > 0.6)]
        picks = [int(rng.choice(np.nonzero(m)[0])) for m in kinds if m.any()]
    idx = val_idx[picks]

    ckpt = torch.load(os.path.join(run_dir, "best.pt"), map_location="cpu", weights_only=False)
    model = DCE(ckpt["image_hw"], **ckpt["model_cfg"])
    model.load_state_dict(ckpt["model"])
    model.eval()
    with torch.no_grad():
        recon = model(x[idx].float())[0]   # clean input (no augmentation); eval uses z = mu

    cols = ["Depth image (input)", "Collision image (target)", "Reconstruction", "Absolute error"]
    fig, axes = plt.subplots(len(idx), len(cols), figsize=(3.1 * len(cols), 2.0 * len(idx) + 0.8), squeeze=False)
    kw = dict(cmap="viridis_r", vmin=0, vmax=mr)
    for r, i, rc in zip(axes, idx, recon):
        R, T, D = x[i, 0].float().numpy() * mr, y[i, 0].float().numpy() * mr, rc[0].numpy() * mr
        r[0].imshow(R, **kw)
        r[1].imshow(T, **kw)
        im = r[2].imshow(D, **kw)
        er = r[3].imshow(np.abs(D - T), cmap="magma", vmin=0, vmax=2.0)
        rmse = float(np.sqrt(((D - T) ** 2).mean()))
        name = SCENE_NAME.get(SCENES[int(scene[i])], SCENES[int(scene[i])])
        r[0].set_ylabel(f"{name}\nmin. range {R.min():.2f} m", fontsize=8)
        r[3].set_ylabel(f"RMSE {rmse:.2f} m", fontsize=8)
        r[3].yaxis.set_label_position("right")
        for a in r:
            a.set_xticks([]); a.set_yticks([])
    for a, t in zip(axes[0], cols):
        a.set_title(t, fontsize=9)
    fig.subplots_adjust(left=0.06, right=0.94, top=0.95, bottom=0.10, wspace=0.08, hspace=0.12)
    fig.colorbar(im, cax=fig.add_axes([0.06, 0.05, 0.64, 0.015]), orientation="horizontal", label="Range (m)")
    fig.colorbar(er, cax=fig.add_axes([0.73, 0.05, 0.21, 0.015]), orientation="horizontal", label="Error (m)")
    fig.savefig(out, dpi=110, bbox_inches="tight")
    print(out, "epoch", ckpt.get("epoch"), "val samples", picks)
    print("keys:", " ".join(keys[i] for i in idx))


if __name__ == "__main__":
    main()
