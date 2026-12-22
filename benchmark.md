# PiRepro · π0.5 VLM training on one RTX 5090

**Peak GPU memory was the clearest gain.** ActGRA reduced peak allocation by 38.0% in the initial three pairs and 37.9% in an independent pair. The table includes all basis refreshes. In the first test, the 95th percentile rose from 502.6 to 608.3 ms.

| Test | Optimizer | Timed updates | Peak allocated (GiB) | Mean (ms) | Median (ms) | P95 (ms) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Three short pairs | AdamW | 144 | 25.03 | 447.7 | 440.1 | 502.6 |
| Three short pairs | ActGRA | 144 | 15.53 | 425.4 | 388.5 | 608.3 |
| Independent pair | AdamW | 304 | 25.00 | 450.4 | 442.8 | 509.0 |
| Independent pair | ActGRA | 304 | 15.53 | 427.9 | 390.7 | 611.9 |

In the short runs, 126 ordinary ActGRA updates averaged 398.9 ms and 18 refresh updates averaged 611.4 ms. Refreshes collect activations, fit a new basis and transfer optimizer state. The timing excludes the first eight updates of every process. The learning rate warms up over **200** updates, so the short runs only sample that phase.

In the independent pair, mean step time fell by 5.0% over steps 9–312. After learning-rate warm-up, steps 201–312 averaged **450.7 ms** with AdamW and **428.2 ms** with ActGRA. Each method saw the same 112 examples in that interval, including 14 basis refreshes for ActGRA.

## What happened to prediction loss?

I started both methods from π0.5 Base and evaluated the same 48 held-out episodes before training and after 312 updates. The 12 tasks each contributed four held-out episodes. Each episode contributes one equally weighted example. Each CE is the mean over supervised positions in that example, in nats. Lower is better.

| Objective | Base | AdamW at 312 | ActGRA at 312 | ActGRA − AdamW |
| --- | ---: | ---: | ---: | ---: |
| Subtask text | 8.6322 | 4.6778 | 1.1282 | -3.5496 |
| FAST actions | 13.4551 | 9.4913 | 6.0116 | -3.4797 |

ActGRA had lower losses for both objectives on all 48 examples in this one seed. The numerical update rules differ. In the first Gemma query matrix, 129,935 entries changed from initialization with BF16 AdamW and 1,616,815 with the hybrid. The hybrid retains 4-bit rounding residuals, so this comparison cannot isolate the effect of projection. A useful control would use compensated dense updates or FP32 master weights. The FAST branch receives the annotated subtask during evaluation. These losses measure teacher-forced prediction on new episodes of the same tasks. The experiment leaves convergence, unseen-task generalization and closed-loop robot success untested.

## Training and sampling

I used PiRepro’s training code with π0.5 Base weights for the vision encoder, projector and language model (2,923,335,408 parameters). Each update combined two backward passes on one matched episode and frame, followed by one optimizer step. The loss was **0.8 × subtask CE + 1.4 × FAST action CE**. PiRepro supplies the weights. The continuous action expert was absent and memory writing was disabled.

- **Subtask** — Predict the annotated subtask text from the goal and three current camera views.
- **FAST** — Given the annotated subtask, discretized state and four frames per view, predict the discrete codes for 50 action steps. Only the action codes and two closing targets contribute to this branch.

I sampled from 600 reviewed [RMBench](https://huggingface.co/datasets/TianxingChen/RMBench/tree/5d8ff21038fba32ea549e9eee8497aaba9aab5cf) episodes, one window per episode. The short runs used 168 distinct episodes. Across 144 timed updates per method, the loss covered 2,304 subtask targets and 5,987 FAST targets including 5,699 action codes. I excluded all 168 episodes before drawing 312 new training examples (26 per task) and 48 held-out examples. There is no overlap between the three sets. This is a project-specific split.

Each row below represents two separate processes, one per optimizer. The step count includes eight warm-up steps excluded from the time and memory columns. Identical input hashes, learning rates and initial losses were checked within each pair. On the first step of every run, both backward passes produced nonzero gradients at the shared vocabulary. The vision and language query matrices sampled in the first layer and the projector weights all changed.

| Seed | First optimizer | Total steps per method | AdamW (ms) | ActGRA (ms) | AdamW (GiB) | ActGRA (GiB) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 42 | AdamW | 56 | 447.4 | 425.5 | 25.005 | 15.525 |
| 7 | ActGRA | 56 | 448.4 | 425.5 | 25.004 | 15.520 |
| 101 | AdamW | 56 | 447.4 | 425.3 | 25.025 | 15.527 |
| 2026 | ActGRA | 312 | 450.4 | 427.9 | 25.000 | 15.528 |

- **Hardware and software** — One GeForce RTX 5090, PyTorch 2.7.1+cu128, BF16 and activation checkpointing. PiRepro revision `8200fcbd13bc`. Measurements taken 21–22 December 2026.
- **Optimization** — The baseline used fused AdamW throughout. The hybrid projected 126 Gemma matrices (1,981,808,640 parameters) at rank 128, with a refresh every eight updates and fused weight updates with 4-bit residuals. The remaining 941,526,768 parameters used fused AdamW. The baseline updates BF16 weights directly. Both used gradient norm clipping at 1.0 and the same schedule toward a peak learning rate of 5e-6.
- **Measurement** — CUDA-synchronized elapsed time includes both forward and backward passes, gradient clipping, optimizer updates and refreshes. Cached inputs exclude trajectory I/O, image resizing and FAST tokenization. Evaluation and checkpoint I/O are outside timing. Peak is the largest PyTorch allocation after resetting counters at step 8, before evaluation. P95 uses linear interpolation. Each row pools timed updates within a test and optimizer. Repeated steps within a run are correlated.

## Recompute the tables

From a checkout of this repository, run `python verify_benchmark.py` with Python 3.10 or later. The [script](verify_benchmark.py) checks pairing, episode separation, loss values and refresh schedules. It recomputes the statistics from exported records. Retraining requires the PiRepro code, reviewed labels and weights.

[336 short-run updates](assets/pi05-vlm-ce-5090-steps.csv) · [624 extended-run updates](assets/pi05-vlm-ce-5090-extended.csv) · [48 held-out examples](assets/pi05-vlm-ce-5090-heldout.csv) · [Profile](README.md)

In the training CSVs, filter to `timed=1`, average `step_ms` and take the maximum of `running_peak_GiB` per optimizer. The counter resets after step 8. The two CE columns are unweighted.
