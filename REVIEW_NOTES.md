- Move table 8 to the evaluation protocol seciton
- Remove figure 17
- Show one succesful and one failed run in the eval protocol section of eeach environment. using the 2d xy zx layout, keep the failed and non failed trace in the same image

remove:
Episode rollouts replayed for the trajectory figures were likewise executed on Idun (NVIDIA H100
80 GB and NVIDIA A100 40 GB); because these run on different GPU hardware than the reported
test passes, individual outcomes can differ slightly, matching the locked test pass on approximately
85–90 % of layouts

remove: 
with
the highest KL divergence (scaled by 0.2; the two latent sizes are compared in Appendix C), 

remove this detial:  360◦

Add these bulletpoits for future works:


- Improving parts of the stack

The results shows there is good potential in utilizing camera + sonar by fusing latent informaiton, but our results show that concatincation might not be the most effective way to do this. Reducing the latent space to keep the information from fighitng might be an indication of this. Looking at other other work fusing lidar and camera might using attention could be a way to go, ref work. 

Trying other recurrent units, LTSM and SRU look promising.

Encoding image information with simple convoluitonal networks, or work such as DeFM should also be concidered

- Simulation to reality gap
This work was only done in simulation without any evaluation concidering robustness agains the harsh conditions imposed by the underwater conditions and evaluating the architecture on conditions closer to real underwater conditions becomes a natural extension. A natural start to this is by configuring the same evaluation environment as done in this work, but in a higher fidelity simulator with camera emulation based on depth predicitons from a depth predicing network, and emulation of a FLS with intensity and hit retival with noise injection.

- As fairly good results have been obtained in this work, extending this architecture to more complex environments with shapes which are not only primitives should be concidered. This will require an extencion of the current sonar and camera simulation, but would unlock great potential for specializing to partially known environments

- A large part of the failures comes as a consequence of partial observability, and tough this work showes an improvement in handeling partially observable environments, equpiing the uuv with a 360 mechanical sonar, or even 360 sonars will likly increase robustness and is a trivial extencion to this pipeline. 