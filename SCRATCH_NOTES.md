cite marinegym in figure 14

make sure all "we" are changed to something subjective as i am one


# Annotations  
(12/14/2026, 6:02:56 PM)

“both sonar ranges rt” ([Balinov, p. 23](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=30&annotation=35CW659V)) whats meant witch both sonar ranges, which both?

“xy” ([Balinov, p. 23](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=30&annotation=5EHZG3TS)) remove the xy in the indexes here in the velocity.

“(range divided by closing speed along each ray)” ([Balinov, p. 23](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=30&annotation=SNG9X6R5))

“(full-height columns in a 3D arena whose obstacle geometry is depth-invariant),” ([Balinov, p. 29](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=36&annotation=N4VR2XG5)) vertical pillars to make the the policy only have to consider horizontal paths

“(vertically displaced openings requiring depth changes)” ([Balinov, p. 29](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=36&annotation=EKUXD9UD)) remove parethesis

“(all openings fixed at the start depth, ∆z = 0)” ([Balinov, p. 29](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=36&annotation=HZ4W2W7H)) " a set where all the windows are at the starting depth of the agent, so no searching is required"

“, with no failed runs)” ([Balinov, p. 30](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=37&annotation=UCCUEZLK)) remove this small part

“all” ([Balinov, p. 30](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=37&annotation=TIQ4VEER))

“all reported” ([Balinov, p. 30](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=37&annotation=X56WVQ55)) remove this filler

“hree NVIDIA RTX PRO 4500 Blackwell GPUs (32 GB each)” ([Balinov, p. 30](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=37&annotation=9NBS4FMI)) Just say say the model name and the GB, do not specify each. remove this detail from the method section, its a duplication. Keep the detail here instead.

“measuring KL divergence” ([Balinov, p. 31](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=38&annotation=6IJ2R6JV))

“Near RMSE” ([Balinov, p. 31](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=38&annotation=ZXJRSLCQ)) remove this column, if its not reffered to.

“Adding the walls images lowers the near-range error on the walls test set (near RMSE 0.858 m, against 0.941 m for the first encoder, not shown in Table 8) without degrading accuracy on the other scenes, where both encoders agree within 0.03 m. Near pixels are reconstructed best in the vertical-pillars scene (0.97 m) and worst in the suspended 3D clutter scene (about 1.5 m), where obstacles appear at every depth. The training curves of both encoders are given in Appendix B.” ([Balinov, p. 31](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=38&annotation=BZDFYESH)) remove this. Write that adding samples from the walls scene unsurprisingly made iti perform bettert on an environment with walls. In the decoder method in the start, add a sentence saying that two datasets were used for practical reasons, and for a fair evaluation of the walls scene.

“simply adding a 360◦ mechanical scanning sonar is ill-suited to agile obstacle avoidance due to its slow sweep rate, and planar 360◦ coverage would still leave the vehicle blind to vertical apertures;” ([Balinov, p. 42](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=49&annotation=AC5XV3CE)) instead say that adding side-scan sonar covering a an unseen fov beneath the FoV of the FLS and camera, and to the sides of the body itself, mechanical imaging sonars could also periodically cover the rear of the robot. 3D imagining sonars could also be an interesting alternative or compliment to depth from camera in such an architecture.

“On hold (revisit later): Coupling the reactive RL policy with an explicit local ego-centric 3D occupancy/voxel grid (Hornung et al., 2013; Oleynikova et al., 2017), analogous to elevation maps used for quadrupedal locomotion in alpine terrain (Miki et al., 2022), and discussing the trade-off with underwater odometry/SLAM drift.” ([Balinov, p. 43](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=50&annotation=GJJTQWKQ)) Remove this bullet point

“A Training stability” ([Balinov, p. 48](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=55&annotation=FUNL4BLS)) remove this section, add to own document not added into main compilation

“Training of the depth encoders” ([Balinov, p. 48](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=55&annotation=76A3HV8Y)) remove this, add to own document not added into main compilation

“Figure 24 and Table 16 compare matched policies using all 64 depth-encoder latent dimensions versus only the 8 dimensions with the highest KL divergence. Keeping the top 8 dimensions improves success in 6 of 8 matched pairs on the best checkpoint” ([Balinov, p. 49](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=56&annotation=8YDBVYTE)) Keep this remove the rest of the paragraph

“Policies use GRU unless marked MLP.” ([Balinov, p. 49](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=56&annotation=VZYL8JCF)) remove this small part of the comment

“D Declaration of the use of generative AI” ([Balinov, p. 50](zotero://select/library/items/ZP8LT64C)) ([pdf](zotero://open-pdf/library/items/2KZF8EVG?page=57&annotation=5QZYLK8I)) Remove this