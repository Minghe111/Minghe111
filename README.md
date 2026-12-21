![Minghe Li — Robot learning and manipulation](assets/robot-learning.svg)

I'm a master's student in Robotics Science and Engineering at **Northeastern University, China**. I studied Automation at Jiangsu University of Science and Technology, where I got my start in embedded systems and motor control.

**When a robot finishes one step, what should it remember for the next?** I work on vision–language–action (VLA) models, from the instructions they receive to the actions they execute.

## Featured project · [RMBench Memory Labeling](https://github.com/Minghe111/rmbench-memory-labeling)

A robot presses a button, then returns a block to its original mat. The current image can show where the block **is**. To put it back, the robot needs to know where it **started**.

[![Synthetic animation of two grippers and the lifetimes of six memory facts](https://raw.githubusercontent.com/Minghe111/rmbench-memory-labeling/main/assets/memory-timeline.gif)](https://github.com/Minghe111/rmbench-memory-labeling/blob/main/assets/memory-timeline.mp4)

I built a review tool that links each claim to camera frames and checks which facts reach training samples. The animation illustrates a synthetic example from the repository.

[Run the example](https://github.com/Minghe111/rmbench-memory-labeling#try-it-locally) · [View the annotations](https://github.com/Minghe111/rmbench-memory-labeling/blob/main/examples/semantic-review.json) · [Download MP4](https://github.com/Minghe111/rmbench-memory-labeling/raw/refs/heads/main/assets/memory-timeline.mp4)

## Research and engineering

- **Instruction following** · I worked on semantic retrieval and action conditioning to help manipulation policies follow differently worded instructions. *Manuscript submitted.*
- **Bimanual manipulation** · I set up a RealMan RM65-B simulation in RoboTwin with two five-finger hands and head and wrist cameras. I inspected 20 simulated grasp demonstrations to trace when contact led to a lift and when the object slipped.
- **Closed-loop control** · I study how a robot can check the result of an action before moving on. In MuJoCo, I used a PiPER arm to test whether visual feedback could guide successive pushes toward a target.

## Tools I use

**Learning** · Python, PyTorch, JAX, openpi, LoRA<br>
**Simulation and data** · MuJoCo, SAPIEN, RoboTwin, LIBERO, HDF5<br>
**Teleoperation** · My forks of [XRoboToolkit Python bindings](https://github.com/Minghe111/XRoboToolkit-PC-Service-Pybind) and [teleoperation examples](https://github.com/Minghe111/XRoboToolkit-Teleop-Sample-Python) from [XR-Robotics](https://github.com/XR-Robotics)
