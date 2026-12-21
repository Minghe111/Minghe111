![Minghe Li — Robot learning and manipulation](assets/robot-learning.svg)

I'm a master's student in Robotics Science and Engineering at **Northeastern University, China**. I studied Automation at Jiangsu University of Science and Technology, where I got my start in embedded systems and motor control.

**When a robot finishes one step, what should it remember for the next?** I work on vision–language–action (VLA) models, from the instructions they receive to the actions they execute.

## Featured project · [RMBench Memory Labeling](https://github.com/Minghe111/rmbench-memory-labeling)

A robot presses a button, then returns a block to its original mat. The current image can show where the block **is**. To put it back, the robot needs to know where it **started**.

[![Synthetic animation of two grippers and the lifetimes of six memory facts](https://raw.githubusercontent.com/Minghe111/rmbench-memory-labeling/main/assets/memory-timeline.gif)](https://github.com/Minghe111/rmbench-memory-labeling/blob/main/assets/memory-timeline.mp4)

I built a review tool that links each claim to camera frames and checks which facts reach training samples. The animation illustrates a synthetic example from the repository.

[Run the example](https://github.com/Minghe111/rmbench-memory-labeling#try-it-locally) · [View the annotations](https://github.com/Minghe111/rmbench-memory-labeling/blob/main/examples/semantic-review.json) · [Download MP4](https://github.com/Minghe111/rmbench-memory-labeling/raw/refs/heads/main/assets/memory-timeline.mp4)

## Efficient VLM training · PiRepro and EffectRelay

I integrated **ActGRA** into both projects to reduce the memory and compute cost of training vision–language models. In **PiRepro**, I projected gradients for 126 Gemma weight matrices into rank-128 subspaces and synchronized the compressed gradients across GPUs. I used FSDP2 to shard the remaining parameters.

![PiRepro versus dense AdamW. Mean step time fell 46.0% from 31.016 to 16.738 seconds. Peak allocated memory per GPU fell 31.2% from 20.792 to 14.298 GiB.](assets/pirepro-actgra.svg)

*PiRepro benchmark · Both runs started from the same weights and followed the same sampling schedule. I averaged step time over updates 2–20 and measured peak PyTorch memory allocation across both GPUs over all 20 updates.*

In **EffectRelay**, I reused ActGRA to train a single VLM on memory, subtask, action and spatial targets. With ActGRA enabled throughout, I reduced the number of auxiliary samples while keeping 32 action windows per update. On one RTX 5090, this cut step time from **18.16 to 9.45 seconds** (48% shorter).

## Research and engineering

- **Instruction following** · I worked on semantic retrieval and action conditioning to help manipulation policies follow differently worded instructions. *Manuscript submitted.*
- **Bimanual manipulation** · I set up a RealMan RM65-B simulation in RoboTwin with two five-finger hands and head and wrist cameras. I inspected 20 simulated grasp demonstrations to trace when contact led to a lift and when the object slipped.
- **Closed-loop control** · I study how a robot can check the result of an action before moving on. In MuJoCo, I used a PiPER arm to test whether visual feedback could guide successive pushes toward a target.

## Tools I use

**Learning** · Python, PyTorch, JAX, openpi, LoRA, ActGRA, FSDP2<br>
**Simulation and data** · MuJoCo, SAPIEN, RoboTwin, LIBERO, HDF5<br>
**Teleoperation** · My forks of [XRoboToolkit Python bindings](https://github.com/Minghe111/XRoboToolkit-PC-Service-Pybind) and [teleoperation examples](https://github.com/Minghe111/XRoboToolkit-Teleop-Sample-Python) from [XR-Robotics](https://github.com/XR-Robotics)
