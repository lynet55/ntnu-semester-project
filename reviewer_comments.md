# Reviewer Comments Checklist

> **Reviewer attribution:** The annotations below come from two separate Zotero PDF exports.
> - **Reviewer 1** (`ANSLEET7`, exported `12/13/2026 11:42:40 AM`) — high-level structure, motivation, novelty claim, and contributions (Title page, TOC, pp. 1–2).
> - **Reviewer 2** (`AYS267W7`, exported `12/13/2026 11:42:53 AM`, comments marked `BB:` / `AI:`) — detailed line-by-line review from p. 1 up to Ch. 7 (*Results*, p. 29; comments from 11 Dec 2026 stop there).

---

## Reviewer 1

*Source: Zotero item [`ANSLEET7`](zotero://select/library/items/ANSLEET7) (exported `12/13/2026, 11:42:40 AM`)*

### Action Items

- [x] **p. 1 (Title page)** ([pdf](zotero://open-pdf/library/items/AV4S85HW?page=1&annotation=DAWZ8NZG)) — On `"Balin Balinov"`: Remember to include your supervisor and co-supervisor.
- [x] **p. 1 (Introduction — Motivation)** ([pdf](zotero://open-pdf/library/items/AV4S85HW?page=6&annotation=PUI7IGKI)) — On `"Aquaculture is a prominent example: ..."`: Too much focus on aquaculture motivation considering that the obtained results and demonstrations do not feature aquaculture environments. Broaden the motivation to dynamic environments in the marine domain and mention several domains.
  <details>
  <summary>Reviewer 1's AI-assisted example paragraph</summary>

  > Unmanned underwater vehicles (UUVs) are increasingly employed for inspection, monitoring, maintenance and intervention operations in complex underwater environments. These applications span several domains, including offshore oil and gas installations, subsea energy infrastructure, offshore renewable energy systems, harbours, marine transportation, aquaculture and scientific exploration. Typical tasks include inspecting subsea structures and pipelines, monitoring offshore foundations and mooring systems, surveying underwater infrastructure, inspecting marine habitats and performing maintenance and intervention operations. Such activities often require UUVs to operate in close proximity to complex structures, where limited visibility, restricted manoeuvring space, environmental disturbances and the presence of obstacles introduce significant challenges. These environments may contain static structures, such as pipelines, cables, foundations, support structures and subsea equipment, as well as moving obstacles, including marine organisms, fish schools, suspended equipment, other underwater vehicles and structures moving under the influence of currents and waves. For example, during the inspection of subsea installations, a vehicle must navigate around structural components, pipelines, cables and mooring lines while maintaining sufficient proximity to collect reliable sensor data. Similarly, operations in aquaculture net pens require vehicles to navigate close to flexible nets and moving fish while avoiding collisions with the surrounding environment. Common to these operations is that the vehicle must navigate safely and reliably through confined, cluttered and potentially dynamic three-dimensional environments while maintaining close proximity to the structures and objects being inspected or manipulated. To navigate such environments, UUVs require robust perception, localization, motion planning and control capabilities that enable them to detect and characterize surrounding structures and obstacles, anticipate changes in the environment, and adapt their motion accordingly.

  </details>
- [x] **p. 2 (Introduction — Novelty claim)** ([pdf](zotero://open-pdf/library/items/AV4S85HW?page=7&annotation=IBD5JXAA)) — On `"the author’s knowledge, a navigation policy that combines depth images and sonar and learns its memory internally has not been studied for underwater vehicles."`: Make sure this claim can be supported by an extensive review of related work, or soften/rephrase it.
  <details>
  <summary>Reviewer 1's suggested alternative phrasings</summary>

  - **Option 1:**
    > Although multimodal perception and recurrent reinforcement learning have separately been investigated for underwater navigation, their integration within a single navigation policy remains comparatively underexplored. In particular, the use of recurrent memory to integrate learned representations from depth images and forward-looking sonar, enabling navigation under partial observability, has received limited attention in underwater robotics.
  - **Option 2:**
    > To the best of the authors' knowledge, limited work has investigated recurrent reinforcement learning policies that explicitly fuse depth-image and forward-looking sonar features for underwater navigation. In particular, the contribution of recurrent memory to navigation performance under partial observability and across different environmental geometries remains insufficiently understood.

  </details>
- [x] **p. 2 (Abbreviations)** ([pdf](zotero://open-pdf/library/items/AV4S85HW?page=7&annotation=2WKPW6VZ)) — On `"PPO"`: Make sure to define all abbreviations the first time they are used.
- [x] **p. 2 (Contributions)** ([pdf](zotero://open-pdf/library/items/AV4S85HW?page=7&annotation=6T47HZJY)) — On `"C3"`: Add a 4th contribution discussing why this work is important for autonomous operations with UUVs in complex environments.
  <details>
  <summary>Reviewer 1's suggested wording for C4</summary>

  > Demonstration of the importance of multimodal perception, memory-based decision-making and robust navigation strategies for enabling autonomous UUV operations in complex and dynamic underwater environments. The obtained results demonstrate the potential of the developed simulation framework and learning-based navigation approach to improve UUV autonomy when navigating through cluttered environments with limited perception and partial observability, providing an important step towards more reliable autonomous underwater inspection and intervention operations.

  </details>

### General Notes (No Action Required)

- **p. i (Contents)** ([pdf](zotero://open-pdf/library/items/AV4S85HW?page=2&annotation=FA3U97C4)): *"The overall structure looks good and to the point."*

---

## Reviewer 2

*Source: Zotero item [`AYS267W7`](zotero://select/library/items/AYS267W7) (exported `12/13/2026, 11:42:53 AM`; comments prefixed `BB:` or `AI:`)*
*Scope note (p. 29, [pdf](zotero://open-pdf/library/items/U27A55R2?page=34&annotation=26WMIE59)): **Chapter 7 (Results) and later are not reviewed** — comments from 11 Dec 2026 stop here.*

### Action Items

#### Front Matter & Introduction (pp. 1–2)

- [x] **p. 1 (Abstract / Title)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=1&annotation=U832J6E8)) — On `"using depth and sonar"`: Specify `"using camera depth and forward-looking sonar"`.
- [x] **p. 1 (Introduction)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=6&annotation=T85268GH)) — On `"the question is therefore which onboard sensors can provide the three-dimensional information needed for collision-free navigation"` (also repeated as a standalone note on p. 1): Good statement, but the next two paragraphs describe options without a clear answer. State your opinion before continuing to RL: *"The combination of FLS and depth camera seems to provide a reliable navigation information."*
- [x] **p. 1 (Introduction)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=6&annotation=JDM8LGKL)) — On `"depth image offers"`: Specify `"depth image from camera offers..."`.
- [x] **p. 2 (Research Questions)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=7&annotation=GFAZHVYE), [pdf](zotero://open-pdf/library/items/U27A55R2?page=7&annotation=9P6KX7FF)) — On `"RQ1"` and `"compressed depth images"`: Mention `"depth compression"` in the preceding paragraphs before introducing it in RQ1.

#### Background & Theory (pp. 4–10)

- [ ] **p. 4 (RL Return)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=9&annotation=87BV4SPY)) — On `"return G_t"`: Explain $G_t$ explicitly (*"$G_t$ is the total future reward from time $t$, with later rewards discounted by $\gamma$"*).
- [ ] **p. 4 (Value Functions & Advantage)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=9&annotation=HXYN5Q6T)) — On `"state-value and action-value functions V^π(s), Q^π(s,a), and the advantage A^π = Q^π - V^π (needed later for PPO/GAE)"`: Include explicit definitions and section reference:
  > - "$V^\pi(s)$ is the expected return from state $s$ under policy $\pi$."
  > - "$Q^\pi(s,a)$ is the expected return from taking action $a$ in state $s$, then following $\pi$."
  > - "$A^\pi$ measures whether that action is better or worse than the policy’s usual choice in that state. Proximal Policy Optimization (PPO) and Generalized Advantage Estimation (GAE) use these quantities during training (Sec. ??)."
- [ ] **p. 4 (Control-Loop Figure)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=9&annotation=NNAKKL6L)) — On `"control-loop figure with RL notation: policy → a_t → velocity controller → τ → vehicle → sensors → o_t, R_t"`: Clarify to: *"The proposed control-loop figure with RL notation: policy → action $a_t$ → velocity controller → control command $\tau$ → vehicle → ..."* and add *"where $\tau$ denotes the controller’s command to the vehicle, such as thrust or actuator inputs."*
- [ ] **p. 6 (PPO Objective)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=11&annotation=JU8XW8LG)) — On `"Here"`: Explain the PPO training objective, terms, and GAE equations more clearly.
  <details>
  <summary>Reviewer 2's suggested explanation</summary>

  > This is a PPO (Proximal Policy Optimization) training objective. It combines three parts: improving the policy, fitting a value function, and encouraging exploration.
  > - $L_{\text{clip}}$: the policy loss. It uses the probability ratio $\kappa_t$, comparing how likely the action is under the updated policy $\pi_\theta$ versus the old policy $\pi_{\theta_{\text{old}}}$. The min and clipping keep the policy update from changing too drastically. $\hat{A}_t$ is the estimated advantage: whether the action was better or worse than expected.
  > - $L_V$: the value-function loss. It measures how well the value estimate $V_t$ predicts the return target $G_t$; clipping limits large changes to the value estimate.
  > - $H$: policy entropy, a measure of how varied or uncertain the action choices are. The minus sign means that, when minimizing this loss, the entropy term encourages exploration.
  > - $\lambda_V$ and $\lambda_H$: weights controlling the importance of the value loss and entropy term.
  >
  > The lower equations define the temporal-difference error $\delta_t$, then use it to compute the advantage $\hat{A}_t$ with GAE. $G_t$ is the resulting return target for training the value function. In short: PPO updates the action policy cautiously, learns to predict future returns, and maintains some exploration.

  </details>
- [ ] **p. 7 (Figure 4 — GRU Cell)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=12&annotation=MBH22DUL)) — On `"Figure 4"`: Add more explanation of the GRU cell mechanics in the text.
  <details>
  <summary>Reviewer 2's suggested explanation</summary>

  > Figure 4 shows how a GRU cell combines the current input $x_t$ with the previous hidden state $h_{t-1}$ to produce the new state $h_t$.
  > a) **Compute gates:** The sigmoid ($\sigma$) blocks produce values between 0 and 1. One is the reset gate: it controls how much of $h_{t-1}$ is used when forming the candidate state $\tilde{h}_t$. The other is the update gate $v_t$: it controls how much of the old state to keep versus how much of the candidate to use.
  > b) **Form the candidate:** The reset-gated previous state is combined with the current input and passed through $\tanh$, producing $\tilde{h}_t$.
  > c) **Blend states:** The update gate blends $h_{t-1}$ and $\tilde{h}_t$ to create $h_t$. A gate value near 1 favors the old state; near 0 favors the candidate state.
  > The circles marked $\times$ mean element-wise multiplication, and $+$ means addition.

  </details>
- [ ] **p. 9 (Collision Images)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=14&annotation=P3MLZQL5)) — On `"Collision images"`: Expand the explanation of how collision images are generated from depth images.
  <details>
  <summary>Reviewer 2's suggested paragraph</summary>

  > A collision image is generated from an original depth image to represent how far a robot of a specified size can travel along each camera ray before encountering an obstacle. First, edge detection is applied to the depth image, and a fraction of the detected edge pixels is randomly selected. Using the camera’s pinhole model and the depth values, each selected pixel is projected into 3D. A robot-sized virtual mesh is centered at each resulting 3D point; the meshes are combined and rendered from the camera’s viewpoint to produce a depth image that captures the obstacle inflation around edges.
  >
  > For pixels in the interior regions of obstacles, the method instead converts depth to range—the Euclidean distance from the camera—and subtracts the robot’s radius. It converts the adjusted ranges back to depth values. Finally, the rendered mesh image and this offset depth image are combined by taking the pixel-wise minimum. The resulting collision image approximates the collision-free distance, projected along the camera’s central axis, that a robot of the specified size can travel along each pixel’s ray.
  >
  > The cited method (Kulkarni and Alexis, 2023) assumes a cubical robot model, with edge length $2r$, and describes the resulting collision image as an approximation.

  </details>
- [x] **p. 9 (Typo — GNSS)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=14&annotation=EH87NIZX)) — Fix `"GNNS"` → `"GNSS"`.
- [x] **p. 9 (Typo — Doppler, 2×)** ([pdf 1](zotero://open-pdf/library/items/U27A55R2?page=14&annotation=Q4ST4WP5), [pdf 2](zotero://open-pdf/library/items/U27A55R2?page=14&annotation=WL348KWD)) — Fix both occurrences of `"Dobbler"` → `"Doppler"`.
- [x] **p. 9 (3D FLS note)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=14&annotation=Q8QQIPBK)) — On `"Multi-beam forward-looking sonar"`: State somewhere that *"A 3D forward-looking sonar is a useful alternative to depth camera and the proposed study may be directly implemented based only on such sensor."* *(Covered in Introduction Sec. 1.1 and Conclusion / Future Work.)*
- [x] **p. 9 (Grammar)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=14&annotation=Q3NYXNHL)) — Change `"cameras are heavy effected by the water quality"` → `"Camera performance is heavily affected by water quality."`
- [x] **p. 9 (Typo — actuator)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=14&annotation=ZICLFR4K)) — Fix `"actutor"` → `"actuator"`.
- [x] **p. 10 (MarineGym & Sonar Emulation)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=15&annotation=C3A4NLL9)) — On `"Sonar emulation is also not supported by MarineGym, and is usually implemented manually as raycast (Source)."`: Replace placeholder `(Source)` and rewrite:
  > *"MarineGym’s currently verified environments do not include sonar-based tasks; the project documentation (https://github.com/Marine-RL/MarineGym) lists them as under development. Sonar simulation therefore requires a separate sensor model. One common approach is geometric raycasting, which approximates sonar returns from scene intersections, although it does not model acoustic propagation in full (https://scholarsarchive.byu.edu/cgi/viewcontent.cgi?article=12176&context=etd)."*

#### Related Work & Methodology (pp. 12–25)

- [x] **p. 12 (Clarity / Grammar)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=17&annotation=7WEB34JF)) — On `"The difficult applications of VAEs in the context of underwater navigation is limited..."`: Rewrite for clarity:
  > *"Due to the challenges of the underwater domain, the application of VAEs in underwater navigation remains limited. Instead, most existing works rely on standard convolutional encoders, utilizing architectures such as ResNet-8 (Manderson et al., 2020), ResNet-10 (Shafer and Gal, 2026), or simple convolutional layers to project features into a 1D vector (J. Yang et al., 2025)."*
- [x] **p. 13 (Grammar)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=18&annotation=LE67RNAH)) — Change `"divided three"` → `"divided into three"`.
- [x] **p. 13 (Missing example)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=18&annotation=GBQY5XTA)) — On `"examples"`: State clearly which are the 3 examples (reviewer only sees two in the text below).
- [x] **p. 14 (Abbreviation / Phrasing)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=19&annotation=CRTLHF6H)) — Replace `"Voronoi planner (with RRT fallback)"` → `"Voronoi planner using Rapidly-exploring Random Tree (RRT) fallback"`.
- [x] **p. 14 (Typo)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=19&annotation=M2F86CPR)) — On `"e d"`: Change to `"were"` (check context in PDF).
- [x] **p. 14 (Phrasing)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=19&annotation=K6N3VBYX)) — Change `"policy is proposed"` → `"is here proposed"` to emphasize this work.
- [x] **p. 16 (Notation check)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=21&annotation=4N6TP9TZ)) — On `"(·; w_V)"`: Check whether this should be written explicitly as $V(x_t, s_t^{\text{priv}}; w_V)$. *(Already written explicitly as $V(\mathbf{x}_t, \mathbf{s}^{\mathrm{priv}}_t; \mathbf{w}_V)$ in `Method.tex` Sec. Policy input once symbols are introduced.)*
- [x] **p. 16 (Limitation / Future Work)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=21&annotation=TQKJ5W3N)) — On `"velocity commands are treated as instantaneous"`: Discuss this as a limitation for real field applications and address it in Future Work.
- [x] **p. 16 (Notation formatting)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=21&annotation=PQZW3BHM)) — On `"∆p^b_{goal,t} is the goal position relative to the vehicle in {b} scaled by 0.1, ..."`: Consider listing each symbol definition immediately after the table starting with *"where xxx is ..., yyy is ..."*.
- [x] **p. 16 (Clarification question)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=21&annotation=NEXKW6RN)) — On `"the goal vector"`: Clarify in the text whether the goal vector is constant in World coordinates during the simulation.
- [x] **p. 20 (Figures 9 & 10 Captions — AI-assisted)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=25&annotation=KBKTPEYK)) — Fix minor grammatical issues in Figure 10's caption and make terminology/notation consistent across Figure 9 and Figure 10 (views, dataset splits & boundaries, `"hull clearance"`, American English spelling, and math notation $\{n\}$, $R_t^{\text{img}}$, $D_t$).
  <details>
  <summary>Reviewer 2's AI-suggested LaTeX captions for Figures 9 and 10</summary>

  ```latex
  % Husk å ha \usepackage{amsmath, amssymb} i preamblen for \mathbb og \text
  \begin{figure*}[t]
  \centering
  % \includegraphics[width=\textwidth]{fig9_filename.pdf}
  \caption{\textbf{Depth image sampling procedure.}
  A new obstacle layout is generated every 10 rounds, with one random camera pose sampled per environment in each round. \textbf{(a, b, e)} Example layouts from each scene family in the encoder's training split, shown in top-down (top) and side (bottom, $1.5\times$ vertical stretch) views in the NED frame $\{n\}$. Three of the 10 sampled poses are marked: dots indicate vehicle positions, wedges show the $90^\circ$ horizontal field of view, grey shapes represent obstacles, and the dashed rectangle marks the sampling region. In \textbf{(a, b)}, the solid and dashed lines illustrate the two guaranteed collision-free routes between the start (open circle) and goal (filled circle) rather than driven trajectories. In \textbf{(e)}, windows appear as gaps; only the flanking walls are drawn in the top-down view, and only the upper and lower wall segments are shown unstretched in the side view. \textbf{(c, d, f)} Corresponding raw range images $R_t^{\text{img}} \in \mathbb{R}_{\ge 0}^{72 \times 128}$ at the numbered poses, illustrating near-to-far hull clearances: $0.34\,\text{m}$, $0.79\,\text{m}$, and $1.41\,\text{m}$ in (a); $0.14\,\text{m}$, $0.62\,\text{m}$, and $1.10\,\text{m}$ in (b); and $0.11\,\text{m}$, $0.42\,\text{m}$, and $0.95\,\text{m}$ in (e). Darker shading indicates closer obstacles, while the lightest shade corresponds to the $10\,\text{m}$ maximum range (or no return), by which $R_t^{\text{img}}$ is divided to obtain the normalized depth image $D_t$.}
  \label{fig:depth_sampling}
  \end{figure*}

  \begin{figure*}[t]
  \centering
  % \includegraphics[width=\textwidth]{fig10_filename.pdf}
  \caption{\textbf{Distribution of sampled vehicle positions across layouts.}
  For each scene family, 150 poses are randomly drawn from the encoder's training split (comprising 4,412 valid samples out of 5,008 attempts for pillars, 4,530 for floating objects, and 3,520 for walls) and plotted in top-down (top) and side (bottom, $1.5\times$ vertical stretch) views in the NED frame $\{n\}$. Marker shapes and shades indicate the target hull-clearance interval for each pose, while the dashed rectangle marks the sampling region. Because obstacle placements vary across layouts, objects are omitted. In the top-down views, the tick on each marker indicates the vehicle's heading.}
  \label{fig:sampled_poses}
  \end{figure*}
  ```

  </details>
- [x] **p. 22 (Sentence length — AI comment)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=27&annotation=BRDLAUSX)) — On `"Table 3 summarises the actor architecture and tunable parameters, together with the memoryless MLP baseline (the same actor without the GRU) used to test whether the task needs memory (Section 7.5), and the critic."`: Split or tighten the sentence so `"and the critic"` does not feel tacked on at the end.
- [x] **p. 25 (Clarification)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=30&annotation=DAMP7T69)) — On `"dynamics"`: Specify `"vehicle dynamics"` *(reviewer wrote `"vesicle dynamics"`, likely a typo for vehicle/vessel dynamics)*.

### General Notes (No Action Required)

- **p. 1 (Infrared depth cameras)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=6&annotation=NUG2H97N)): *"Long sentence but it can stay as it is."*
- **p. 29 (Results)** ([pdf](zotero://open-pdf/library/items/U27A55R2?page=34&annotation=26WMIE59)): *"Chapter 7 and later are not reviewed. Comments from 11 Dec 2026 are to this point."*
