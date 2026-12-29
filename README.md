![Minghe Li — RealMan dual-arm robot, lab workspace and bottle handling](assets/realman-lab.jpg)

# Minghe Li · Robot learning and control

I study how robots use language and memory to choose their next action. **When an object moves out of view, what does the robot need to remember to finish the task?**

I'm a master's student in Robotics Science and Engineering at **Northeastern University, China**. I studied Automation at Jiangsu University of Science and Technology, where I got my start in embedded systems and motor control.

[Explore a three-camera rollout](https://github.com/Minghe111/rmbench-memory-labeling/blob/main/assets/rmbench-rollout.mp4) · [Inspect training benchmarks](benchmark.md) · [Trace VR tracking packets](https://github.com/Minghe111/XRoboToolkit-PC-Service-Pybind)

## Featured project · [RMBench Memory Labeling](https://github.com/Minghe111/rmbench-memory-labeling)

A robot moves a block to the center of a table, presses a button and returns the block to its original mat. At the button press, the camera shows where the block is. Which mat did it come from?

I built a tool to trace each memory claim back to camera frames and forward to the samples used for training. Across **600 demonstrations on 12 tasks**, selecting frames around memory handoffs covered **9,058 of 9,058** text changes. Uniform sampling caught **3,136** with the same review budget.

[Compare sampling methods](https://github.com/Minghe111/rmbench-memory-labeling/blob/main/references/handoff-audit.md) · [Inspect a recorded handoff](https://github.com/Minghe111/rmbench-memory-labeling/blob/main/examples/rollout-events.json)

[Run the example](https://github.com/Minghe111/rmbench-memory-labeling#try-it-locally) · [View the annotations](https://github.com/Minghe111/rmbench-memory-labeling/blob/main/examples/semantic-review.json)

## Efficient VLM training · PiRepro and EffectRelay

I adapted [PocketRL’s ActGRA](https://github.com/dualverse-ai/pocketrl) to train vision–language models in two robotics projects. **PiRepro** projects gradients for 126 Gemma matrices into rank-128 subspaces. In multi-GPU training, I synchronize the compressed gradients and shard the remaining parameters with FSDP2. **EffectRelay** uses ActGRA to train a shared VLM on memory, subtask, action and spatial targets.

**π0.5 VLM on one RTX 5090.** I measured the cost of learning subtask text and FAST action tokens on [RMBench](https://huggingface.co/datasets/TianxingChen/RMBench/tree/5d8ff21038fba32ea549e9eee8497aaba9aab5cf). Across three paired runs, ActGRA saved **9.50 GiB of peak allocated memory (38.0%)**. Updates took **5.0% less time on average**, including basis refreshes.

[![Three paired PiRepro runs. AdamW and ActGRA used 25.03 and 15.53 GiB and averaged 447.7 and 425.4 ms per update.](assets/pi05-vlm-ce-5090.svg)](benchmark.md)

A separate 312-update run per optimizer measured **37.9% lower peak memory**. After learning-rate warm-up, mean update time fell from **450.7 to 428.2 ms**. Refreshes still raised P95 latency.

[Timing and held-out losses](benchmark.md) · [Recompute the results](verify_benchmark.py) · [Per-step data](assets/pi05-vlm-ce-5090-steps.csv)

## Research and engineering

- **Instruction following** · I worked on semantic retrieval and action conditioning to help manipulation policies follow differently worded instructions. *Manuscript submitted.*
- **Bimanual manipulation** · I set up a RealMan RM65-B simulation in RoboTwin with two five-finger hands and head and wrist cameras. I inspected 20 simulated grasp demonstrations to trace when contact led to a lift and when the object slipped.
- **Closed-loop control** · I study how a robot can check the result of an action before moving on. In MuJoCo, I used a PiPER arm to test whether visual feedback could guide successive pushes toward a target.

## Teleoperation tools

When a robot stops following a headset, I first check whether new body packets are arriving or the client is reading a stale pose. My [Python binding changes](https://github.com/Minghe111/XRoboToolkit-PC-Service-Pybind) expose per-stream counters and timing for that check.

Official resources · [XRoboToolkit PC service](https://github.com/XR-Robotics/XRoboToolkit-PC-Service) · [Simulation examples](https://github.com/XR-Robotics/XRoboToolkit-Teleop-Sample-Python) · [MagicBot Z1 SDK](https://github.com/MagiclabRobotics/magicbot-z1_sdk)

## Tools I use

**Learning** · Python, PyTorch, JAX, openpi, LoRA, ActGRA, FSDP2<br>
**Simulation and data** · MuJoCo, SAPIEN, RoboTwin, LIBERO, HDF5
