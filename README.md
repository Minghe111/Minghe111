<p><a href="https://minghe111.github.io/Minghe111/#rollouts"><img src="assets/realman-lab.jpg" width="100%" alt="Minghe Li. RealMan robot and two lab views. Open the robotics reel."></a></p>

<p>I'm <strong>Minghe Li</strong>, a master's student in Robotics Science and Engineering at <strong>Northeastern University, China</strong>. I study vision–language–action models and humanoid control.</p>

<p><strong>Did the button press work?</strong> Once the button springs back, a single image may not tell us. I study how robots use what they saw and did earlier to choose their next action.</p>

<p><strong><a href="https://minghe111.github.io/Minghe111/#rollouts">▶ Watch the robotics reel · 46 s</a></strong><br>
<a href="benchmark.md">Training benchmarks</a> · <a href="https://github.com/Minghe111?tab=repositories">Repositories</a></p>

<h2>Selected work</h2>

<h3>01　Precision insertion</h3>

<p>A plug can look aligned while its pins are still above the socket. I test whether a controller that processes new frames during motion releases the plug at the right time and recognizes success. <em>In progress.</em></p>

<p><a href="https://minghe111.github.io/Minghe111/#insertion"><img src="assets/portfolio/insertion.gif" width="100%" alt="A simulated PiPER arm inserts a charger. The close-up shows the pins entering the socket before the gripper opens."></a></p>

<p><a href="https://minghe111.github.io/Minghe111/#insertion">▶ Watch insertion · 10 s</a><br>PiPER in MuJoCo. Two views of one successful attempt.</p>

<h3>02　Language-guided manipulation</h3>

<blockquote>
<p>“Pick up the cup and avoid the bowl.”<br>“Pick up the bowl and avoid the cup.”</p>
</blockquote>

<p>On a real robot, our team tested whether a policy follows a rephrased request and switches targets when the objects trade roles. I worked on how the policy uses related instructions to choose an action. <em>Manuscript submitted.</em></p>

<h3>03　MagicBot Z1 · VR teleoperation</h3>

<p>I captained Northeastern University’s pentathlon team at the <strong>2026 World Humanoid Robot Games</strong>. I integrated and tested the Z1’s VR controls and video feedback for walking and arm movements.</p>

<p><a href="https://minghe111.github.io/Minghe111/#whole-body"><img src="assets/portfolio/whole-body.gif?v=z1vr" width="100%" alt="An operator wearing a VR headset guides the tethered MagicBot Z1 as it releases a pink block and nudges it into position on a puzzle board."></a></p>

<p><a href="https://minghe111.github.io/Minghe111/#whole-body">▶ Watch Z1 teleoperation · 29 s</a><br>Watch the operator’s hand and the robot’s wrist, then follow the fingertips as they adjust the pink block. The preview runs at 1.8× speed. The video shows selected moments at normal speed.</p>

<h4>Falcon · Wrist tracking in MuJoCo</h4>

<p>How closely can the wrists follow a target while the robot walks? With wrist compensation and predictive collision avoidance, mean tracking error fell by <strong>12.5%</strong>, from 24.38 mm with the original controller to 21.35 mm. Error decreased in <strong>114 of 120</strong> paired simulation trials.</p>

<p><a href="https://minghe111.github.io/Minghe111/#falcon">▶ Watch the Falcon simulation and comparison · 10 s</a></p>

<h3>04　EffectRelay</h3>

<p>The robot must press a button exactly once and return the block. I compare full presses with shallow attempts to see when the robot retries and when it moves on.</p>

<p><a href="https://minghe111.github.io/Minghe111/#return"><img src="assets/portfolio/return.gif" width="100%" alt="Three synchronized cameras show a simulated robot moving a block, pressing a button and returning the block to its blue pad."></a></p>

<p><a href="https://minghe111.github.io/Minghe111/#return">▶ Watch the block return · 11 s</a><br>RMBench simulation. One rollout at 2× speed in the video.</p>

<h3>05　PiRepro × RMBench</h3>

<p>Three lids hide three colored blocks. To reveal red, green and blue in order, the robot must remember where each color was before the lids went on.</p>

<p><a href="https://minghe111.github.io/Minghe111/#uncover"><img src="assets/portfolio/uncover.gif" width="100%" alt="The blocks start in green, red, blue order. The robot covers them and lifts the middle, left and right lids in sequence."></a></p>

<p><a href="https://minghe111.github.io/Minghe111/#uncover">▶ Watch the reveal · 10 s</a><br>RMBench simulation at 6× speed in the video. <a href="https://github.com/Minghe111/rmbench-memory-labeling">Annotation tool</a></p>

<p>I built a closed-loop evaluation around π0.5, demonstrated skills and execution feedback. Across three simulated tasks, the system completed <strong>30/30 trials with history</strong> and <strong>11/30 after key history was cleared</strong>. A visual rule with memory also completed 30/30.</p>

<p><em>Animated previews are shortened or sped up. Each video link opens the full clip.</em></p>

<h2>Training and tools</h2>

<p>I adapted <a href="https://github.com/dualverse-ai/pocketrl">PocketRL’s ActGRA</a> for vision–language training in PiRepro and EffectRelay. In three paired π0.5 runs on one RTX 5090, peak allocated memory fell from <strong>25.03 to 15.53 GiB</strong> while training on subtask text and FAST action tokens.</p>

<p><a href="benchmark.md">Benchmark and held-out losses</a> · <a href="verify_benchmark.py">Reproduce the analysis</a> · <a href="https://github.com/Minghe111/XRoboToolkit-PC-Service-Pybind">VR tracking diagnostics</a></p>

<p><strong>Learning</strong>　PyTorch · JAX · openpi · FSDP2<br>
<strong>Robotics</strong>　MuJoCo · SAPIEN · RoboTwin · ROS 2</p>
