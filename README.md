<p><a href="assets/featured/rollouts.mp4"><img src="assets/realman-lab.jpg" width="100%" alt="Minghe Li · Northeastern University, China. RealMan robot and two views of our lab. Play the robotics reel."></a></p>

<p>I'm <strong>Minghe Li</strong>, a master's student in Robotics Science and Engineering at <strong>Northeastern University, China</strong>. I work on vision–language–action models and humanoid control.</p>

<p><strong>How can a robot tell whether a button press worked once the button springs back?</strong> I study how robots use visual history and feedback to decide what to do next.</p>

<p><a href="assets/featured/rollouts.mp4"><strong>▶ Watch the 46-second reel</strong></a>　·　<a href="benchmark.md">Training benchmarks</a>　·　<a href="https://github.com/Minghe111?tab=repositories">Public repositories</a></p>

<h2>Selected work</h2>

<h3>01　Streaming control for precision insertion · In progress</h3>

<p>A plug can look aligned while its pins are still above the socket. I built a controller that processes new camera frames while the arm moves. I test when it releases the plug and whether it correctly reports success.</p>

<p><a href="assets/featured/insertion.mp4"><img src="assets/featured/insertion.gif" width="100%" alt="A simulated PiPER arm seats a charger and opens its gripper. A synchronized close-up shows the pins entering the socket."></a></p>

<p><a href="assets/featured/insertion.mp4">▶ Watch the insertion</a> · PiPER in MuJoCo · Two views of one successful attempt</p>

<h3>02　Language-guided manipulation on a real robot</h3>

<blockquote>
<p><em>Example instructions</em><br>“Pick up the cup and avoid the bowl.”<br>“Pick up the bowl and avoid the cup.”</p>
</blockquote>

<p>I worked on how a compact robot policy retrieves related instructions and uses them to choose an action. On a physical robot, our team tested whether rephrasing a request preserved the action and swapping the objects changed it. <em>Manuscript submitted.</em></p>

<h3>03　MagicBot Z1 · Whole-body control and teleoperation</h3>

<p>I captained a team from Northeastern University in the pentathlon at the <strong>2026 World Humanoid Robot Games</strong>. I integrated and tested the Z1 teleoperation system on hardware, coordinating arm motion with walking and working with teammates on VR input and video feedback.</p>

<p><a href="assets/featured/whole-body.mp4"><img src="assets/featured/whole-body.jpg" width="100%" alt="Two independent Z1 simulations. Falcon tracks wrist targets while walking on the left. The right view replays recorded PICO controller input."></a></p>

<p>In a separate MuJoCo study, wrist compensation and predictive collision avoidance reduced mean wrist tracking error by <strong>12.5%</strong> against the original Falcon controller. Error fell in <strong>114 of 120</strong> paired trials.</p>

<p><a href="assets/featured/whole-body.mp4">▶ Watch both simulations</a> · Falcon walking on the left · Recorded PICO inputs on the right</p>

<h3>04　EffectRelay · Remembering the outcome of an action</h3>

<p>The button must register exactly one press. I compare a full press with a shallow attempt, then check whether the robot uses that history to retry or return the block to its starting pad.</p>

<p><a href="assets/featured/return.mp4"><img src="assets/featured/return.jpg" width="100%" alt="A bimanual robot presses a red button and returns a block to its original blue pad. The head and both wrist cameras show the same rollout."></a></p>

<p><a href="assets/featured/return.mp4">▶ Watch the block return</a> · RMBench simulation · One recorded rollout at 2× speed</p>

<h3>05　PiRepro × RMBench · Memory across manipulation tasks</h3>

<p>Three lids hide three colored blocks. To uncover red, green and blue in order, the robot has to remember where each color was before the lids went on.</p>

<p><a href="assets/featured/uncover.mp4"><img src="assets/featured/uncover.jpg" width="100%" alt="The initial order is green, red, blue. A simulated robot covers the blocks and lifts the middle, left and right lids in that order."></a></p>

<p>I built a closed-loop evaluation around π0.5, a library of demonstrated skills and execution feedback. Across three simulated tasks, the system completed <strong>30/30</strong> trials with history and <strong>11/30</strong> after key history was cleared. A visual rule with memory also completed <strong>30/30</strong>.</p>

<p><a href="assets/featured/uncover.mp4">▶ Watch the reveal</a> · RMBench simulation at 6× speed · <a href="https://github.com/Minghe111/rmbench-memory-labeling">Memory annotation tool</a></p>

<h2>Training and tools</h2>

<p>I adapted <a href="https://github.com/dualverse-ai/pocketrl">PocketRL’s ActGRA</a> for vision–language training in PiRepro and EffectRelay. In three paired π0.5 runs on one RTX 5090, peak allocated memory fell from <strong>25.03 to 15.53 GiB</strong> while training on subtask text and FAST action tokens.</p>

<p><a href="benchmark.md">Benchmark and held-out losses</a> · <a href="verify_benchmark.py">Reproduce the analysis</a> · <a href="https://github.com/Minghe111/XRoboToolkit-PC-Service-Pybind">VR tracking diagnostics</a></p>

<p><strong>Learning</strong>　PyTorch · JAX · openpi · FSDP2<br>
<strong>Robotics</strong>　MuJoCo · SAPIEN · RoboTwin · ROS 2</p>
