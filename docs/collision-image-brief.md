# Brief: collision images (DCE reconstruction target)

Hand-over for a session investigating how the collision images are made. Written 2026-11-25.

## What a collision image is

Kulkarni & Alexis 2023 (`kulkarni2023task`, Sec. 3.2): per pixel, how far the vehicle can travel
along **that pixel's ray** before its body touches a surface. The DCE (a VAE) takes the depth
image as input and is trained to reconstruct this image, so the latent keeps collision-relevant
free space instead of every depth detail.

Steps, as implemented:
1. **Edges**: pixels on the near side of a range jump > `JUMP` (0.3 m) to a 4-neighbour, which
   is also > `SLOPE_RATIO` (3) × the change to the opposite neighbour (the slope test stops floors
   and walls seen at a grazing angle from counting as edges).
2. **Sample** `EDGE_FRACTION` (0.5) of the edge pixels at random and back-project each to a 3D
   point `P = R * ray` (camera frame: x right, y down, z forward).
3. **D_M**: put a vehicle-sized axis-aligned box on every point and ray cast all boxes (exact
   ray–box slab test, NumPy).
4. **D_offset** = R − front: every range moved closer by the part of the vehicle ahead of the
   camera (0.10 m for the box; r = 0.3 m for the old cube).
5. **D_coll** = min(D_M, D_offset), clipped to [0, 10 m].

Robot shapes: cube with half-edge `R_ROBOT` = 0.3 m (collision set D001-C030), or box
`ROBOT_BOX` = (half width 0.30, half height 0.15, 0.10 ahead of / 0.45 behind the camera)
(collision set D001-C030b, used by the final encoder `dce_D001_box_25903576`).

## Where the code is

Simulator repo, worktree `~/uuv-sim/uuv-rl-env-environment` (branch `environment`):

| File | Role |
|---|---|
| `encoder/collision_image.py` | The algorithm: `camera_rays`, `edges`, `robot_extents`, `cast_cubes`, `collision_image(R, rays, rng, r)`. Its `main()` draws a debug pipeline figure (with segmentation). |
| `encoder/collision_images.slurm` | Precomputes the caches for a dataset, one array task per `task_<i>` folder; `BOX=0.30,0.15,0.10,0.45` selects the box. Writes `shard_NNNNN_coll_r0.30.npy` / `shard_NNNNN_coll_box0.30x0.15x0.10x0.45.npy` next to each shard. |
| `encoder/train_dce.py` | `load_dataset`, `cache_path`, `robot_of`, `compute_collision_images` (computes missing caches on first use), `drop_saturated` filter (perturbed views with > 90 % of target pixels below 0.05 m). |
| `encoder/dce.py`, `encoder/dce.yaml` | The VAE and its config (`data.robot_box`, `data.robot_radius`). |
| `encoder/render_dce.py` | Debug render of reconstructions (with segmentation). |
| `encoder/docs/collision_image.md` | Definition, implementation table, example figure, note on collision labels. |
| `encoder/datasets.md` | Dataset registry; D001 entry with the collision-set notes (slope test, "finding 6" box). |
| `encoder/docs/collision_pipeline.png`, `coll_box_vs_cube.png` | Earlier debug figures. |

Data: `experiments/datasets/D001_mix_r3x6_k2/task_<i>/` (100,406 images, 96 shards, uint16 mm
range in `depth`, `camera.yaml` per task: 128×72 px, 90° FOV, fx = 64 px). The sampler's depth
is already a **range** (`distance_to_camera`), not z-depth.

Report repo `~/ntnu-semester-project` (`scripts/`, reproducible figure renders):

| File | Role |
|---|---|
| `scripts/render_collision_pipeline.py` | Step-by-step figure (5 columns: depth, edges + sampled points, D_M, D_offset, D_coll) for validation samples #3307, #2723, #8261, box robot, rng seed 0. Imports `collision_image.py` unchanged from `/work/encoder`. |
| `scripts/render_dce_recon.py` | Reconstruction figure (depth, collision target, reconstruction, error). |
| `scripts/render_figures.slurm` | Runs both in the container: `sbatch scripts/render_figures.slurm` from the report root. Writes `figures/collision_pipeline.png`, `figures/dce_recon.png`. |
| `scripts/make_dce_curve.py` | Regenerates `figures/dce-curve.tex` from the training logs (stdlib only). |

Running: container `/cluster/work/$USER/containers/isaac-sim-5.1-marinegym.sif` (torch, numpy,
matplotlib, PyYAML via `${ISAAC_PY}`), repo bound to `/work`. CPU queue `CPUQ`, account
`share-iv-mtp`; 48 GB only for the reconstruction render (it loads the whole dataset), the
pipeline render needs little.

## Where it appears in the report

- Method, Sec. `sec:depth-encoder`, paragraph "Collision image", and Figure `fig:collision-pipeline`.
- Results, Sec. `sec:results-encoder`, Figure `fig:dce-recon` and the paragraph on why the target differs from the depth image.
- Background, subsection "Collision images": the user's original paragraph, still marked
  "COME BACK TO THIS, its not right", with the review note below as a LaTeX comment.

## Review note on the Background paragraph (known errors)

Compared with Kulkarni & Alexis (2023, Sec. 3.2) and `encoder/docs/collision_image.md`:
- **Wrong**: it says the result is "the collision free distance projected along the central axis
  of the camera". It is the free distance along **each pixel's own ray**, a range per pixel.
- **Unclear**: "edges selected randomly to be used for meshes": edge pixels are sampled and
  back-projected to 3D points, and a robot-sized cube/box is placed on each point and ray cast
  (D_M).
- **Unclear**: "internal pixels are simply offset by the robot size": **all** pixels are moved
  closer (D_offset), and the collision image is the pixel-wise minimum min(D_M, D_offset).
- **Outdated**: the final encoder uses the box, not a cube.

## Things worth checking

- Edge sampling is random: the training caches and the report figure (seed 0) sample different
  points; does the target change much between draws?
- Edges missed or spurious: slope test on floors and tank walls; thin obstacles; the no-hit
  border at 10 m (pixels with no hit stay at max range unless a box covers them).
- Box vs cube: shape of the inflation (wider than tall), and the 0.10 m front offset.
- Near-contact views saturate to ~0 everywhere (485 perturbed views dropped by `drop_saturated`;
  1,136 anchors kept).
- Episode `collision` labels come from the 360° sonar, often outside the camera's ±45°; they are
  not image labels (see `collision_image.md`, "Notes on labels").
