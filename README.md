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

<h3>03　MagicBot Z1</h3>

<p>I captained Northeastern University’s pentathlon team at the <strong>2026 World Humanoid Robot Games</strong>. I integrated and tested teleoperation on the Z1, coordinating walking and arm motion with VR input and video feedback.</p>

<p><a href="https://minghe111.github.io/Minghe111/#whole-body"><img src="assets/portfolio/whole-body.gif" width="100%" alt="Two separate MuJoCo runs show Falcon walking and wrist tracking on the left and offline arm raises from recorded PICO positions on the right."></a></p>

<p><a href="https://minghe111.github.io/Minghe111/#whole-body">▶ Watch both runs · 10 s</a><br>Separate simulations. Falcon on the left, offline PICO replay on the right. The replay keeps the wrists aligned with the forearms.</p>

<p>In a separate Falcon simulation study, wrist compensation and predictive collision avoidance reduced mean wrist tracking error by <strong>12.5%</strong> compared with the original Falcon controller. Error fell in <strong>114 of 120</strong> paired trials.</p>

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
