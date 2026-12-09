# Report Review Notes

> **How we work:** This file mirrors the exact section structure of the report (`main.tex`). Every paragraph, figure, and table is broken down into concrete points so you can review and add comments inline (e.g., under any bullet, add `-> your comment`). Open items and deferred GPU/final-batch tasks are marked `- [ ]`.

---

## Global / Cross-Cutting

- [x] **Equation box theme:** `eqbox` in `main.tex` uses `bb_theme` palette (`#EAF2FB` canvas, `#BFD1E6` rule) with hard edges (`arc=0pt`).
- [x] **Vehicle naming:** Standardised to 6-thruster *BlueROV2* (removed *Heavy*) across text, appendix, and `nav-stack.tex`.
- [x] **RL theory constraint:** Do not alter RL theory in Section 4.1 beyond explicitly requested bullet points.
- [ ] **Environment figure axes:** Verify every rendered environment image has the correct $x^n, y^n$ (NED) axes when regenerating figures in the container (`plot_report_results.py`, `plot_dataset.py`).
- [ ] **Final batch refresh:** Results, tables, and affected Method details (rewards, policy input dims, wall scene, attention architecture) will be updated once the final experiment batch finishes.

---

## 1. Abstract (`Sections/Abstract.tex`)

- [ ] **Not written yet:** Draft after Results and Discussion are finalised.

---

## 2. Preface and Acknowledgements (`Sections/introduction_v2.tex`)

- [ ] **Not written yet:** Move to front matter before Introduction and write acknowledgements.

---

## 3. Introduction (`Sections/introduction_v2.tex`)

### 3.1 Motivation
- **P1 (Application):** UUVs in confined 3D structures (offshore, harbours, aquaculture net pens); 2022 aquaculture stats (51% global seafood, Norway's 2nd largest export, net inspection).
  - [ ] Cite primary FAO 2024 source once added to `references.bib`.
- **P2 (Need for 3D):** Safe 3D clutter navigation requires onboard 3D spatial sensing (no GPS/GNSS underwater; acoustic & optical limitations).
- **P3 (Sonar limitation):** FLS gives long-range 2D range-bearing in turbid water but collapses elevation onto an arc; 3D sonars emerging but uncommon.
- **P4 (Depth images):** Dense 3D per pixel; IR depth fails underwater; stereo / learned underwater depth becoming viable; depth is lighting/texture-invariant for sim-to-real.
  - [ ] Add peer-reviewed underwater depth-estimation source alongside preprints (`wu2025stereoadapter`, `surfslam`).
- **P5 (RL & learned navigation):** RL learns navigation directly from high-dimensional depth (quadrupeds/aerial DCE); GPU-parallel underwater sims (MarineGym) enable large-scale training.
  - [ ] Consider adding Lai et al. 2026 (*JFR*) for RL underwater path planning.
- **P6 (Partial observability $\to$ sonar + memory):** Narrow/short-range underwater camera creates POMDP; combining FLS + internal recurrent memory is unexplored underwater (prior work uses explicit maps or frame stacking).

### 3.2 Research Questions
- **RQ1:** Adapting compressed-depth navigation (aerial/legged) to a UUV and combining with FLS in 2D and 3D clutter.
- **RQ2:** Complementary spatial information and fusion challenges of FLS + compressed depth in 2D vs. 3D scenes.
- **RQ3:** Effect of internal policy memory (MLP vs. GRU) under underwater partial observability.

### 3.3 Contributions
- **C1:** Adaptation of DCE compressed-depth pipeline to BlueROV2 in MarineGym, fused with FLS features, trained with a custom APPO implementation (RQ1).
- **C2:** Empirical analysis of sonar–camera fusion, sensor observability in 2D vs. 3D, and MLP vs. GRU + memory-reset ablations (RQ2, RQ3).
- **C3:** Lightweight NVIDIA Warp ray-casting backend for FLS and depth camera integrated into MarineGym, plus fixed single-goal and balanced multi-goal benchmarks (RQ1–RQ3).
- [ ] **Check against final work:** Verify whether to add a contribution on reward shaping / collision guarantees once final results are in.
- [ ] **Challenges section:** Decide whether to add a dedicated subsection on challenges (in Introduction or Discussion).

### 3.4 Scope and limitations
- **P1 (Simulation, generic scenes, currents, tuning):** Simulation-only; generic obstacle environments; rendered depth (not estimated from RGB); ocean currents/disturbances excluded; proof-of-concept scope keeps hyperparameter tuning reasonable.
- **P2 (Sensor suite & rates):** Limited to FLS + monocular depth camera (excluding sideways/downward sonars); both sampled synchronously at 6.25 Hz (0.16 s), ignoring asynchronous readings/latency vs. real hardware rates (Oculus M750d up to 40 Hz at 12 m; underwater cameras typically 15–30 Hz).

### 3.5 Outline
- **P1:** Section-by-section roadmap (Section 4 covers RL, RNNs, encoders, sensors, and simulator, keeping the vehicle model minimal with full equations in Appendix A).

---

## 4. Background (`Sections/Background.tex`)

### 4.1 Reinforcement Learning
> *Note: Keep RL theory untouched except for explicitly requested additions.*
- **Intro + Fig. 1 (`agent_env_loop.tex`):** Agent–environment interaction loop (Sutton & Barto).
- **Problem formulation:**
  - MDP tuple $\mathcal{M} = (\mathcal{S}, \mathcal{A}, \mathcal{P}, R, \mathcal{P}_0, \gamma)$ following Sutton & Barto (removed Song).
  - Objective of maximising expected future discounted return (Eq. `eq:rl-objective`), value functions $V^\pi, Q^\pi$, and Bellman optimality equation (Eq. `eq:bellman`).
  - Partial observability (POMDP) where policy acts on observation history $\pi_\theta(\mathbf{a}_t \mid o_{\le t})$.
  - [ ] Resolve remaining inline TODO bullets if desired (POMDP observation model $\mathcal{O}$, control-loop figure).
- **Model-free and model-based RL:**
  - Single concise paragraph contrasting model-based vs. model-free and on-policy vs. off-policy, noting PPO's dominance in continuous control (original extended text preserved in `Sections/trashcan/model_free_based.tex`; no TD-MPC).
- **Policy gradient methods:**
  - Progression from tabular RL $\to$ neural-network function approximation / Deep Q-Learning (DQN) $\to$ policy gradient methods (REINFORCE + advantage estimation $\hat{A}_t$) $\to$ PPO building on Schulman's TRPO and GAE.
  - [ ] Add citation for Schulman et al. 2016 (GAE) and TRPO in `references.bib` if needed.
- **Actor-critic methods + Fig. 2 (`actor_critic.tex`):**
  - PPO (on-policy) vs. SAC (off-policy).
  - Fig. 2 (`bb_theme` TikZ): distinguishes **Train and test time (deployed)** actor–environment loop from **Training only (discarded at test time)** critic & update loop.
- **Proximal Policy Optimization + Alg. 1 (`alg:ppo`):**
  - Clipped surrogate objective, value Huber loss, entropy bonus (Eqs. `eq:ppo-total`–`eq:ppo-entropy`), and GAE (Eqs. `eq:ppo-td`–`eq:ppo-gae`).
- **Asymmetric Actor-Critic and APPO (`sec:appo-theory`):**
  - Actor conditioned on $o_{\le t}$; critic conditioned on privileged state $\mathbf{s}^{\mathrm{priv}}_t$ during training only (`pinto2018asymmetric`).
- **4.1.1 Reinforcement learning algorithm:**
  - MarineGym ships with OmniDrones' standard PPO; APPO in this project is a custom implementation extending it.

### 4.2 Recurrent policies
- **P1 + Fig. 3 (`rnn-unrolled.tex`):** Definition of RNN ($\mathbf{h}_t = f(\mathbf{h}_{t-1}, \mathbf{x}_t)$) and unrolled diagram.
  - [ ] Add one motivating sentence linking partial observability to recurrent memory.
- **P2 (Vanilla RNN limits):** Long-range dependencies and vanishing/exploding gradients.
- **P3 (LSTM):** Cell state $\mathbf{c}_t$ and gating operations (Hochreiter & Schmidhuber; Olah).
- **P4 + Fig. 4 (`gru-cell.tex`):** GRU combining forget/input gates into update gate and merging cell/hidden state (Cho et al.).

### 4.3 Autoencoders and VAEs
- [ ] **Not written yet:** Add concise AE/VAE & $\beta$-VAE theory.

### 4.4 Collision images
- [ ] **Not written yet:** Add concise explanation of DCE collision-image inflation (`kulkarni2024dce`).

### 4.5 Mapless navigation
- [ ] **Skeleton added (`sec:mapless-navigation`):** Empty placeholder as requested; write when ready.

### 4.6 Underwater vehicle model
- **Types of UUVs:**
  - [ ] **Not written yet:** Brief ROV vs. AUV distinction (keep minimal).
- **Sensor suite:**
  - **P1 (Acoustic):** EM attenuation (no GNSS); turbidity/depth; USBL, DVL, mechanical scanning sonar vs. multibeam FLS.
  - **P2 (Vision & proprioceptive):** Monocular/stereo cameras (water quality, scattering); IMU and pressure sensor.
  - **P3 (3D challenge):** Short summary sentence on 3D underwater perception challenge.
  - [ ] Optional: integrate inline TODO note on underwater LiDAR attenuation (`zhu2025machinery`).

### 4.7 Simulation (`sec:marinegym`)
- **P1 (MarineGym overview):** GPU-native hydrodynamics (PyTorch tensor plugin for Fossen) + Isaac Sim PhysX/RTX; outperforms CPU sims (HoloOcean, DAVE, Stonefish); native sonar/camera emulation gap.
  - [ ] Replace `(Source)` placeholder at end of P1 with citation.
- **BlueROV2 in MarineGym:**
  - **P1 (Notation):** MarineGym uses Fossen's notation ($\boldsymbol{\eta}$ in NED $\{n\}$, $\boldsymbol{\nu}$ in body $\{b\}$, $\boldsymbol{\tau}$); points to Appendix A.
  - **P2 + Eq. `eq:dynamics`:** Rigid-body (PhysX) + hydrodynamic (Fossen) decomposition.
  - **P3 (Actuators):** Rotor dynamics + quadratic thrust with dead zone; built-in Blue Robotics T200 thrusters.
- **FLS model (`sec:fls-model`) + Fig. 5 + Alg. 2 (`alg:fls-warp`):**
  - **P1–P2 + Eqs. `eq:sonar-subray`–`eq:sonar-beam`:** Endpoint-exclusive $N_r$-beam grid, $N_{\mathrm{el}} \times N_{\mathrm{az}}$ sub-ray fan per beam, nearest-hit collapse across elevation aperture (verified against `sonar.py` and `warp_raycast.py`).
  - **Alg. 2 (`alg:fls-warp`):** Analytic GPU Warp multi-sub-ray ray-casting kernel over primitive obstacles.

---

## 5. Related Work (`Sections/RelatedWork.tex`)

### 5.1 Learned navigation from onboard perception
- **P1:** End-to-end vs. hybrid local planning (`xiao2022motion`); common learned local-nav structure (exteroceptive encoder + proprioceptive/goal + history/sequence model); aerial/legged focus leaves underwater transfer open.

### 5.2 Representing depth for the policy
- **P1 (Why depth & compression):** Lighting/texture invariance; compressing redundant depth pixels to low-dim latent speeds RL (`hoeller2021learning`, `raffin2019decoupling`).
- **P2 (CNNs & VAEs in robotics):** DQN $\to$ CNNs in aerial/legged/underwater nav; convolutional VAEs filtering noise; underwater ResNet/CNN encoders and `deowan2026unified` world model.
- **Task-driven compression:** NTNU ARL lineage (`kulkarni2023semantically`, DCE `kulkarni2023task, kulkarni2024dce`); comparison with `hoeller2021learning` dataset scale (~50k sim + 20k real).
- **Other encoders:** End-to-end CNNs highlighted prominently; MLP on elevation maps (`miki2022learning`); point-cloud transformers (`yuan2025reasan`); depth foundation models (`patel2026defm`).

### 5.3 Memory in navigation policies
- **P1:** Explicit maps vs. implicit RNN spatial memory (`yang2026spatially`); frame stacking vs. recurrent units (`ha2025learning`, `morad2023popgym`).
- **P2:** Implicit state estimation inside policy (MLP-GRU `kulkarni2024dce`, FC-GRU `sawant2026crossmodal`) vs. explicit recurrent belief-state estimator (LSTM `hoeller2021learning`).

### 5.4 Learned navigation underwater
- **P1:** Classical global+local modular pipelines vs. learning-based / end-to-end DRL underwater.
- **P2:** Range-based (`havenstrom2021deep`, `yuan2021auv, yuan2023auv`) and vision/multimodal (`yang2022monocular`, `shafer2026endtoend`) underwater policies; only `yang2022monocular` validated on real vehicle.
- **P3:** Common architectural pattern; temporal context usually frame stacking; prior underwater RNNs use sonar or depth-tracking only, never combined with depth images.
- **Closest work:** `deowan2026unified` (Voronoi/RRT + memoryless RL policy + occupancy map + world model); differs from internal recurrent policy memory.

### 5.5 Research gap
- **3 bullets** mapping directly to RQ1, RQ2, RQ3.

---

## 6. Method (`Sections/Method.tex`)

- **Intro P1:** High-level overview of the mapless FLS + depth-VAE + GRU navigation stack vs. `deowan2026unified`.
- **Fig. 6 (`nav-stack.tex`):** Encoder-only architecture (split exteroceptive/proprioceptive boxes, trapezoid frozen DCE encoder, single recurrent policy block with $\mathbf{h}_{t-1}$ loop, symbolic labels only, BlueROV2).
- **Fig. 7 (`nav-stack-attention.tex`):** Attention-based architecture (cross-modal attention fusion block, same `bb_theme` style, symbolic labels only).
  - [ ] Verify exact attention-block wiring/labels against final attention model once finalised.

### 6.1 Problem formulation
- **P1 + Eq. `eq:observation`:** POMDP state/observation groups; refers back to Eq. `eq:rl-objective` in Background for expected discounted return maximisation.
- **P2 (Asymmetric actor-critic):** States APPO formulation explicitly (actor uses onboard obs at train & test; critic uses privileged state at train only, discarded at deployment); contrasts with `deowan2026unified`.
- **P3 + Eq. `eq:action`:** Action $\mathbf{a}_t \in [-1,1]^4$ scaled to velocity reference $\boldsymbol{\nu}^*_t = \mathbf{S}\mathbf{a}_t$; 0.16 s decision period, 0.02 s velocity controller, velocity commands assumed instantaneous at decision timescale; episode lengths (750 / 1500 decisions).
- **Fig. 8 (`fig:problem-scenes`):** 2D pillars and 3D floating objects scenes.
  - [ ] **Walls environment:** Add presentation and figure panel for the walls environment.
  - [ ] Regenerate pathless 3D PDFs (`plot_report_results.py --only scene3d`) in container.
- **Coordinate frames:** Refers back to Section 4.7 (`sec:marinegym`) and Appendix A without repeating notation.
  - [ ] **Cross-check:** Verify internal coordinate/axis conventions in MarineGym vs. `deowan2026unified`.

### 6.2 Policy input
- **P1 + Tab. `tab:train_obs`:** Actor (train & test) vs. Critic (train only, discarded at test) split moved here; table placed at top and split into Actor $\mathbf{x}_t$ and Critic $\mathbf{s}^{\mathrm{priv}}_t$.
  - [ ] **Cross-check:** Verify every row and dimension of `tab:train_obs` against the final run config (including exact critic privileged dimensions).
- **P2 + Eq. `eq:policy-input`:** Actor feature vector $\mathbf{x}_t \in \mathbb{R}^{56}$ and proprioceptive/goal terms.
- **P3 (Sonar features):** 16 sectors of 4 rays + front min + front risk feature.
  - [ ] **TTC details:** Removed for now; revisit and re-add exact TTC formulation once final run is locked.
- **P4 (Bounds features):** 6 inward face normals scaled by proximity within 3 m.
- **P5 + Eq. `eq:depth-features`:** 8 top-KL VAE latent dimensions, standardised and clipped to $\pm 5$; sonar-only (48) and camera-only (38) variants.

### 6.3 Depth encoder
- **P1:** DCE VAE pipeline on $72\times 128$ depth images across scene families (links to Fig. 8, Section 6.8/6.8.1, Section 6.9).
  - [ ] **Wall scene:** Describe how the wall scene is handled in depth-encoder dataset generation / training.
- **P2 + Figs. 9–12 (`dataset_sampling`, `sampled_poses`, `collision_combined`, `dataset_split`) + Tab. `tab:dataset-split`:** Pose sampling, spatial coverage, collision-image inflation ($r_{\mathrm{robot}} = 0.2$ m), dataset splits (old Fig. 7 `scenes.tex` removed).
  - [ ] Re-run `plot_dataset.py --only sampling split` in container to refresh NED axes and solid split bar colours.
- **P3 + Eq. `eq:vae-total`:** $\beta$-VAE loss ($\beta = 1$, Appendix B), 64-dim pretraining $\to$ 8 top-KL dims (Appendix C), frozen during RL.
  - [ ] **Latent dim & scaling review:** Confirm latent-dimension selection and standardisation choices against final baseline.
  - [ ] **Choice of $\beta$ review:** Clarify whether $\beta = 1$ was chosen purely on reconstruction/KL loss or also with policy tests (note: earlier policy tests may no longer be valid with the new baseline).

### 6.4 Recurrent policy
- **P1 + Eq. `eq:recurrent-policy` + Tab. `tab:gru-arch`:** GRU hidden-state update, rationale for GRU over LSTM (`kulkarni2024dce`, `sawant2026crossmodal`), and architecture/tunables table (input MLP, GRU $n_h=128$, post-MLP, Gaussian head, reset rule, MLP baseline).
  - [ ] Cross-check GRU hidden size $n_h$ and architecture justification against final run.

### 6.5 Reward
- **P1 + Eq. `eq:rewards` + Tab. `tab:reward-weights`:** Grouped weighted-sum reward equation (goal progress, obstacle safety, motion/bounds/effort, terminal) + structured table including weights, expressions, and all thresholds/constants.
  - [ ] **Final-run update:** Update weights, terms, and thresholds in `tab:reward-weights` to match the final batch.

### 6.6 Training
- **P1:** Custom APPO implementation referencing Section 4.1 (`sec:appo-theory`) and Section 6.2 (`sec:policy-input`); 1000 iterations, sequential rollout replay, fresh layouts per episode.
- **P2 + Tab. `tab:training-params` + Tab. `tab:training-setups`:** Hyperparameter table scoped by Shared PPO / Actor / Critic, plus training setups table.
  - [ ] Cross-check `tab:training-params` and `tab:training-setups` against final batch configs.

### 6.7 Curriculum learning (`sec:curriculum`)
- [ ] **Not written yet (skeleton added):**
  - [ ] Add individual renders of each curriculum difficulty level placed side by side in LaTeX.
  - [ ] Specify the success-rate threshold used to advance between difficulty levels.

### 6.8 Training environment (`sec:env`)
- **P1:** MarineGym dynamics (PhysX + Fossen), emulated sensors (RTX for dataset, Warp for RL), random primitive obstacles.
- **P2 + Fig. 13 (`fig:bluerov2`):** 6-thruster BlueROV2 selection via MarineGym, URDF + `deowan2026unified` hydrodynamic parameters, payload exclusion of FLS (default camera included).
- **6.8.1 Sonar and camera emulation (`sec:sonar-emulation`):**
  - **P1 (FLS):** Oculus M750d 750 kHz parameters (64 beams, 130° horiz., 20° elev., $21\times 5$ sub-rays, 0.1–12 m, Warp kernel).
  - **P2 (Camera) + Fig. 14 (`fig:sensor-setup`):** Pinhole $128\times 72$, 90° HFOV (58.7° VFOV), 0.2–10 m, Warp backend, sensor offsets on vehicle; figure placed inline with `[H]` and compact legend/subfigures.
  - [ ] **W&B eval planes:** Write a script to render an $xy$ / $xz$ plane illustration from the W&B evaluations in `bb_theme` colours and add here.

### 6.9 Evaluation protocol (`sec:evaluation`)
- **P1:** Fixed unseen evaluation sets (64 main, 256 extended), deterministic mean action.
- **Single goal (A-to-B) + Fig. 15 (`fig:eval-single-goal`) + Fig. 16 (`fig:scenes-shifted`):** Corridor constraints, success/failure criteria, shifted-distribution test layouts.
  - [ ] Re-run `plot_report_results.py --only single seq` in container for NED-annotated PDFs.
- **Goal sequences + Fig. 17 (`fig:eval-sequence`) + Fig. 18 (`fig:scenes-3d`):** 5-subgoal sequences (long, H-turn, V-turn) and 256-layout position-balanced construction.
- **Wall evaluation:**
  - [ ] Add description and `bb_theme`-styled illustration for the wall evaluation benchmark.
- **Metrics:** Success/collision rates, subgoals reached, all-5 rate, per-segment collision rate & median time, sonar visibility replay (*in fan*, *seen then lost*, *never seen*).
- **Memory ablation:** Intact vs. goal-switch reset vs. periodic 16-step (2.56 s) reset.

---

## 7. Results (`Sections/Results.tex`)

> *Deferred until final experiment batch is complete.*

- [ ] **Final batch update:** Replace/update all bullet points, figures, and tables with results from the final batch (including walls and attention architecture).
- **7.1 Sonar and camera, single goal:** Fig. 19 (`fig:r16`) + Tab. `tab:r16` (currently R16 vs. R14; note step-count mismatch TODO).
- **7.2 Subgoal sequences: sensors and architecture:** Figs. 20–23 (`fig:r17`, `fig:r17-collisions`, `fig:r17-paths-flt`, `fig:r17-paths-pil`) + Tab. `tab:r17`.
- **7.3 Memory ablation:** Figs. 24–25 (`fig:memory`, `fig:memory-ph1`) + Tabs. `tab:memory`, `tab:memory-ph1`.

---

## 8. Discussion (`Sections/Discussion.tex`)

- [ ] **8.1 Interpretation of results:** Not written yet (draft once final batch results are in).
- [ ] **8.2 Limitations:** Not written yet.
- [ ] **8.3 Sim-to-real considerations:** Not written yet.

---

## 9. Conclusion and Future Work (`Sections/Conclusion.tex`)

- [ ] **Conclusion summary:** Not written yet.
- [ ] **9.1 Future Works — 9.1.1 Foundation-model depth encoders:** Expand TODO on replacing task-specific VAE with pretrained depth foundation models (e.g., DeFM `patel2026defm`).

---

## Appendices (`Sections/Appendix.tex`)

### Appendix A: Vehicle model (`app:vehicle-model`)
- **P1–P4:** Fossen 6-DOF kinematics, rigid-body + hydrodynamic dynamics, and 6-thruster BlueROV2 allocation referencing MarineGym URDF and `deowan2026unified`.

### Appendix B: KL weight of the depth encoder (`app:beta-sweep`)
- **P1 + Fig. 26 + Tab. `tab:beta-sweep`:** 5-value $\beta$ sweep (0.3 to 30) on test and shifted test sets; $\beta = 1$ selected.

### Appendix C: Size of the depth latent (`app:latent-size`)
- **P1 + Figs. 27–29 + Tabs. `tab:latent-k`, `tab:latent-small`, `tab:latent-policy`:** Active dims (31/64), top-KL vs. PCA reduction, small trained encoders (8/16), and single-goal policy comparison ($k \in \{0, 8, 16, 64\}$).
  - [ ] Re-evaluate whether policy-level latent ablation (`tab:latent-policy`) needs updating under the new baseline.
