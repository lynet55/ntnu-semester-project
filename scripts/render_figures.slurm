#!/bin/bash
# Render the depth-encoder reconstruction figure of the report from the trained encoder and its
# dataset. Runs scripts/render_dce_recon.py in the Isaac Sim container (torch, numpy, matplotlib),
# with the uuv-rl-env repo bound to /work and this scripts/ folder to /scripts. Writes into ../figures/.
#
#   sbatch scripts/render_figures.slurm          (from the report repo root)
#
# Inputs (uuv-rl-env, worktree appo-gru-envs):
#   experiments/datasets/D002_mix_rand_k0            dataset and collision-image cache
#   experiments/encoders/dce/dce_D002_b1_26373088    encoder of the pillars/floating policies (best.pt)
#SBATCH --job-name=report_figures
#SBATCH --partition=CPUQ
#SBATCH --account=share-iv-mtp
#SBATCH --time=00:30:00
#SBATCH --mem=64G
#SBATCH --cpus-per-task=4
#SBATCH --output=/cluster/work/%u/report_render/%x_%j.out
set -euo pipefail
REPORT=${REPORT:-${SLURM_SUBMIT_DIR}}
REPO=${REPO:-/cluster/home/${USER}/uuv-sim/uuv-rl-env-appo-gru-envs}
SIF=${SIF:-/cluster/work/${USER}/containers/isaac-sim-5.1-marinegym.sif}
RUN=experiments/encoders/dce/dce_D002_b1_26373088
SAMPLES=${SAMPLES:-}   # validation samples or keys; empty = picked per scene and range (seed 1)
mkdir -p /cluster/work/${USER}/report_render

apptainer exec --cleanenv --writable-tmpfs --home "/cluster/work/${USER}/isaac_cache/home" \
  --bind "${REPO}:/work" --bind "${REPORT}/scripts:/scripts" --bind "${REPORT}/figures:/figures" \
  --pwd /work "${SIF}" bash -c 'exec "${ISAAC_PY:-/isaac-sim/python.sh}" "$@"' _ \
  /scripts/render_dce_recon.py "${RUN}" /figures/dce_recon.png ${SAMPLES}
echo "Done: ${REPORT}/figures/dce_recon.png"
