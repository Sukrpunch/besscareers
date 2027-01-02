STATS = ["172061", "151252"]

R1506 = ("A3: ANSI/A3 R15.06-2025 industrial robot safety standard",
         "https://www.automate.org/robotics/news/new-ansi-a3-r15-06-2025-american-national-standard-for-industrial-robot-safety-now-available-for-purchase")
A3DOCS = ("A3: robot safety standard documents", "https://www.automate.org/robotics/safety/robot-safety-standard-documents")
ISO1 = ("ISO 10218-1:2025, industrial robots", "https://www.iso.org/standard/73933.html")
ISO2 = ("ISO 10218-2:2025, industrial robot applications and cells", "https://www.iso.org/standard/73934.html")
ISO25785 = ("ISO 25785-1 (under development): dynamically stable industrial mobile robots", "https://www.iso.org/standard/91469.html")
UL3300 = ("UL 3300: service, communication, information, education and entertainment robots",
          "https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3300")
OSHA = ("OSHA: robotics overview", "https://www.osha.gov/robotics")
ROS = ("ROS 2 documentation", "https://docs.ros.org/en/rolling/index.html")
MUJOCO = ("MuJoCo documentation", "https://mujoco.readthedocs.io/en/stable/overview.html")
ISAACSIM = ("NVIDIA Isaac Sim documentation", "https://docs.isaacsim.omniverse.nvidia.com/latest/index.html")
ISAACLAB = ("Isaac Lab documentation", "https://isaac-sim.github.io/IsaacLab/main/index.html")
HAZMAT = ("49 CFR 173.185: shipping lithium batteries",
          "https://www.ecfr.gov/current/title-49/subtitle-B/chapter-I/subchapter-C/part-173/subpart-E/section-173.185")

GUIDES = [
    dict(
        slug="robotics-software-engineer", role="Robotics Software Engineer",
        title="Humanoid Robotics Software Engineer",
        desc="Middleware, planning and on-robot software: the work and related pay.",
        occ=["151252"],
        intro="Robotics software engineers build the software that turns sensors and motors into a machine that does a task. On a humanoid that means many joints, tight timing and a system that falls over if it gets things wrong.",
        do=[
            "Write drivers, middleware and real-time control interfaces",
            "Integrate perception, planning and manipulation into working behaviours",
            "Build logging, replay and debugging tools",
            "Test in simulation and then on hardware",
            "Own releases and updates across a fleet",
        ],
        skills=[
            ("Programming", "C++ and Python on Linux"),
            ("Middleware", "ROS 2, DDS and message design"),
            ("Real time", "Scheduling, latency and fieldbuses such as EtherCAT and CAN"),
            ("Engineering practice", "Version control, automated tests and hardware-in-the-loop"),
        ],
        creds=[
            ("Computer science, robotics or engineering degree", "Common, though strong projects count"),
            ("Working robot projects you can show", "Often more persuasive than coursework alone"),
            ("Open-source contributions", "Evidence that others can read and use your code"),
        ],
        getin="Engineers from autonomous vehicles, drones, industrial automation, games and embedded systems bring relevant skills. Put a small ROS 2 project on a simulated robot and document what failed and why.",
        faq=[
            ("Do I need a PhD?", "Not for most software engineering roles. Research-heavy positions in learning and control more often ask for graduate study."),
            ("C++ or Python?", "Both. C++ is common close to the hardware; Python is common in tooling and machine learning."),
        ],
        related=["robot-controls-engineer", "robot-learning-engineer", "robot-perception-engineer"],
        sources=[ROS, MUJOCO],
    ),
    dict(
        slug="robot-controls-engineer", role="Robot Controls Engineer",
        title="Locomotion and Controls Engineer",
        desc="Balance, walking and manipulation control for legged robots.",
        occ=["172141", "151252"],
        intro="Controls engineers make the robot stay upright and move with purpose. The work combines dynamics, optimisation and often learned policies, and it has to survive real floors, real loads and imperfect sensors.",
        do=[
            "Model robot dynamics and identify actuator behaviour",
            "Design balance, walking and whole-body controllers",
            "Estimate state from joint, inertial and contact sensing",
            "Move controllers from simulation to hardware safely",
            "Analyse falls and change the design or the control to prevent repeats",
        ],
        skills=[
            ("Theory", "Rigid body dynamics, feedback control, optimisation, model predictive control"),
            ("Estimation", "Kalman filtering and sensor fusion"),
            ("Tools", "MuJoCo, Isaac Lab, C++ and Python"),
            ("Hardware", "Motor control, torque sensing and compliance"),
        ],
        creds=[
            ("Mechanical, electrical, aerospace or robotics degree", "Graduate study is common"),
            ("Experience with legged or high-degree-of-freedom systems", "Directly relevant research or competition work helps"),
            ("Hardware debugging experience", "Shows your controller has met reality"),
        ],
        getin="Aerospace guidance, automotive dynamics and industrial servo backgrounds transfer. Build a balancing or walking controller in simulation and be ready to explain where it breaks.",
        faq=[
            ("Classical control or reinforcement learning?", "Teams use both. Knowing the model-based foundations helps you debug a learned policy."),
            ("Why two pay rows?", "These engineers are classified as mechanical engineers in some companies and software developers in others."),
        ],
        related=["robot-actuator-engineer", "robot-learning-engineer", "robot-safety-engineer"],
        sources=[MUJOCO, ISAACLAB, ISO25785],
    ),
    dict(
        slug="robot-learning-engineer", role="Robot Learning Engineer",
        title="Robot Learning Engineer",
        desc="Training policies for manipulation and movement, and getting them onto real robots.",
        occ=["151221", "152051"],
        intro="Robot learning engineers train models that let a robot pick up, move and handle things it was not explicitly programmed for. Data is the constraint: it comes from teleoperation, simulation and the robot's own attempts, and all three cost something.",
        do=[
            "Collect and curate demonstration and simulation data",
            "Train imitation learning, reinforcement learning or vision-language-action models",
            "Build evaluation that measures success on the real robot",
            "Close the gap between simulated and real behaviour",
            "Compress and deploy models to on-board computers",
        ],
        skills=[
            ("Machine learning", "PyTorch or JAX, training at scale, experiment tracking"),
            ("Robotics", "Kinematics, control interfaces and sensor timing"),
            ("Simulation", "Isaac Lab, MuJoCo, domain randomisation"),
            ("Rigor", "Honest evaluation, including failure rates"),
        ],
        creds=[
            ("Computer science, robotics or mathematics degree", "Graduate study is common for research roles"),
            ("Published work or reproducible projects", "Shows you can get a method working"),
            ("Experience running models on real hardware", "Harder to find than simulation-only experience"),
        ],
        getin="Machine learning engineers should learn robot kinematics and control; roboticists should get fluent in modern training pipelines. A low-cost arm and an imitation learning project is a credible demonstration.",
        faq=[
            ("What is sim-to-real?", "Training or testing in simulation and transferring the result to a physical robot, where friction, delay and sensor noise differ."),
            ("What are these pay rows?", "Computer and information research scientists covers research-type work; data scientists is closer to applied model and data roles."),
        ],
        related=["robot-perception-engineer", "robotics-software-engineer", "robot-controls-engineer"],
        sources=[ISAACLAB, ISAACSIM, MUJOCO],
    ),
    dict(
        slug="robot-actuator-engineer", role="Actuator Engineer",
        title="Actuator and Mechatronics Engineer",
        desc="Motors, gears and drives: designing the joints of a humanoid.",
        occ=["172141", "172072"],
        intro="Actuators decide what a humanoid can lift, how fast it moves, how long it runs and what it costs to build. Engineers here trade torque, weight, heat, stiffness and manufacturability against each other, joint by joint.",
        do=[
            "Design motor, transmission, bearing and sensor assemblies",
            "Design drive electronics and thermal paths",
            "Build test rigs and measure torque, efficiency and life",
            "Analyse failures and improve the design",
            "Work with suppliers and manufacturing on cost and tolerance",
        ],
        skills=[
            ("Mechanical", "Gear trains, strain wave and planetary reducers, ball and roller screws, fatigue"),
            ("Electrical", "Brushless motors, field-oriented control, power electronics"),
            ("Analysis", "CAD, finite element and thermal simulation"),
            ("Manufacturing", "Tolerancing and design for assembly"),
        ],
        creds=[
            ("Mechanical, electrical or mechatronics degree", "The usual background"),
            ("Hands-on design and test experience", "Hardware you built and broke is the best evidence"),
            ("PE license", "Rarely required for product design"),
        ],
        getin="Electric vehicle, aerospace actuation, power tool, medical device and drone engineers have closely related experience. Bring a design you can discuss: requirement, calculation, test result and what you changed.",
        faq=[
            ("Mechanical or electrical?", "Both are needed. Teams value people who can talk across the boundary."),
            ("What makes humanoid joints hard?", "High torque in a small, light package that must also absorb impacts and stay cool."),
        ],
        related=["robot-controls-engineer", "robot-hardware-technician", "robot-safety-engineer"],
        sources=[ISO25785, MUJOCO],
    ),
    dict(
        slug="robot-perception-engineer", role="Perception Engineer",
        title="Robot Perception Engineer",
        desc="Cameras, depth and touch: how a robot understands where it is and what it is handling.",
        occ=["172061", "151252"],
        intro="Perception engineers turn raw sensor data into something the robot can act on: where objects are, where people are, where it is and what its hands are touching.",
        do=[
            "Select and calibrate cameras, depth sensors, inertial units and tactile sensors",
            "Build detection, segmentation, pose estimation and mapping pipelines",
            "Run models within on-board compute, power and latency limits",
            "Create datasets and test across lighting, clutter and wear",
            "Work with controls so that uncertainty is handled safely",
        ],
        skills=[
            ("Vision", "Camera models, calibration, 3D geometry, SLAM"),
            ("Machine learning", "Training and optimising vision models"),
            ("Compute", "GPUs, embedded accelerators and C++ performance"),
            ("Testing", "Measuring failure cases, not just average accuracy"),
        ],
        creds=[
            ("Computer science, electrical or computer engineering degree", "Common background"),
            ("Computer vision projects on real sensors", "Shows you have dealt with noise and calibration"),
            ("Embedded performance experience", "Valuable when models must run on the robot"),
        ],
        getin="Autonomous driving, augmented reality, industrial inspection and medical imaging are all relevant. Add manipulation-specific problems such as occlusion by the robot's own hands.",
        faq=[
            ("Why two pay rows?", "Work close to sensors and compute resembles computer hardware engineering; pipeline work resembles software development."),
            ("Is perception just machine learning now?", "Much of it uses learned models, but calibration, geometry and timing still cause many of the real problems."),
        ],
        related=["robot-learning-engineer", "robotics-software-engineer", "robot-hardware-technician"],
        sources=[ROS, ISAACSIM],
    ),
    dict(
        slug="robot-safety-engineer", role="Robot Safety Engineer",
        title="Humanoid Robot Safety Engineer",
        desc="Standards, risk assessment and a machine that can fall: safety work for humanoids.",
        occ=["172111"],
        intro="Safety engineers decide how a robot can work around people without hurting them. A walking robot is a particular problem, because cutting power, the usual way to make a machine safe, can make it fall.",
        do=[
            "Run hazard analysis and risk assessment for the robot and each application",
            "Define safety functions and the performance they must achieve",
            "Plan testing for stops, falls, force limits and faults",
            "Work with certification bodies and customer safety teams",
            "Investigate incidents and near misses",
        ],
        skills=[
            ("Functional safety", "ISO 13849, IEC 61508 and IEC 62061 concepts"),
            ("Robot standards", "ANSI/A3 R15.06, ISO 10218, ANSI/A3 R15.08 for mobile robots"),
            ("Emerging work", "ISO 25785-1 for dynamically stable robots, still in development when last checked"),
            ("Regulation", "OSHA has no robotics-specific standard, so general duty and existing machine rules matter"),
        ],
        creds=[
            ("Safety, mechanical, electrical or controls engineering degree", "Typical background"),
            ("Certified Safety Professional (BCSP)", "Broad safety credential"),
            ("Functional safety certification from an accredited body", "Several certification bodies offer one"),
        ],
        getin="Industrial robot integrators, machine safety, automotive functional safety and aerospace are the natural sources. Read the published robot standards and be able to say where they do not fit a legged machine.",
        faq=[
            ("Is there a humanoid safety standard?", "Not a finished one specific to walking industrial robots when last checked. ISO 25785-1 was under development. Teams draw on existing robot and functional safety standards meanwhile."),
            ("Do home robots fall under the same rules?", "No. Industrial standards do not cover every setting. UL 3300 addresses service and similar robots."),
        ],
        related=["robot-controls-engineer", "robot-deployment-engineer", "robot-actuator-engineer"],
        sources=[R1506, A3DOCS, ISO1, ISO2, ISO25785, UL3300, OSHA],
    ),
    dict(
        slug="robot-deployment-engineer", role="Robot Deployment Engineer",
        title="Robot Deployment and Field Engineer",
        desc="Getting robots working on customer sites, and keeping them working.",
        occ=["172112", "173024"],
        intro="Deployment engineers take a robot out of the lab into a warehouse or factory and make it useful there. They map the task, set up the workspace, train the people and feed what breaks back to engineering.",
        do=[
            "Study the customer task and agree what success means",
            "Carry out site risk assessment and plan the work area",
            "Install, configure and integrate with site systems",
            "Train operators and write procedures",
            "Diagnose faults and report them with useful data",
        ],
        skills=[
            ("Automation", "PLCs, networks, sensors and warehouse or manufacturing software"),
            ("Troubleshooting", "Reading logs and isolating mechanical, electrical or software causes"),
            ("Process", "Cycle time, uptime and continuous improvement"),
            ("People", "Working calmly with customers and floor staff"),
        ],
        creds=[
            ("Engineering or engineering technology degree", "Either level is used"),
            ("Industrial automation or robot integration experience", "The closest match"),
            ("OSHA 10 or 30 outreach training", "Often asked for on industrial sites"),
        ],
        getin="Automation technicians, robot integrators, field service engineers and manufacturing engineers are well suited. Willingness to travel and comfort being the only expert on site matter.",
        faq=[
            ("How much travel is there?", "It depends on the employer, but field roles usually involve time at customer sites."),
            ("Why two pay rows?", "Engineer-level roles resemble industrial engineering; technician-level roles resemble electro-mechanical technicians."),
        ],
        related=["robot-hardware-technician", "robot-safety-engineer", "robotics-software-engineer"],
        sources=[OSHA, R1506],
    ),
    dict(
        slug="robot-hardware-technician", role="Robot Hardware Technician",
        title="Robot Hardware Technician",
        desc="Building, testing and repairing robots: a hands-on way into humanoid robotics.",
        occ=["173024", "173023"],
        intro="Hardware technicians assemble robots, run them on test stands, find faults and fix them. Their notes are often the first sign of a design problem.",
        do=[
            "Assemble joints, harnesses, boards and full robots",
            "Calibrate sensors and actuators",
            "Run test procedures and record results",
            "Repair failed units and track recurring faults",
            "Handle, charge and ship lithium battery packs safely",
        ],
        skills=[
            ("Assembly", "Mechanical assembly, torque procedures, soldering and crimping"),
            ("Measurement", "Multimeter, oscilloscope, basic metrology"),
            ("Computing", "Linux command line and simple scripting"),
            ("Safety", "Battery handling and working around powered, moving hardware"),
        ],
        creds=[
            ("Associate degree or certificate in mechatronics or electronics", "A common route"),
            ("IPC soldering certification", "Recognised for electronics assembly work"),
            ("Military, automotive or aviation maintenance experience", "Transfers well"),
        ],
        getin="Community college mechatronics programs, robotics competitions and maintenance trades are good sources. Bring photos and notes from things you have built or repaired.",
        faq=[
            ("Can a technician become an engineer?", "Yes, often with further study. Test and field experience is a strong base."),
            ("Why do battery rules matter?", "Lithium batteries are regulated as hazardous materials in transport, so shipping a pack or a robot has specific requirements."),
        ],
        related=["robot-deployment-engineer", "robot-actuator-engineer", "robot-perception-engineer"],
        sources=[HAZMAT, ("Global Electronics Association (formerly IPC)", "https://www.electronics.org/")],
    ),
]

Y145 = ("ASME Y14.5: dimensioning and tolerancing",
        "https://www.asme.org/codes-standards/find-codes-standards/y14-5-dimensioning-tolerancing")
IPC = ("Global Electronics Association (formerly IPC): electronics standards", "https://www.electronics.org/")
PART15 = ("47 CFR Part 15: radio frequency devices", "https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15")

GUIDES += [
    dict(
        slug="robot-mechanical-engineer", role="Robot Mechanical Engineer",
        title="Humanoid Robot Mechanical Engineer",
        desc="Structures, hands, housings and thermal design for humanoid robots, with related pay.",
        occ=["172141"],
        intro="Mechanical engineers shape the body of the robot: the frame, limbs, hands, housings and the way heat, cables and batteries fit inside. Every gram has to be moved by a motor, and the design has to survive bumps and falls.",
        do=[
            "Design structures, joints, hands, covers and enclosures",
            "Package actuators, electronics, cables and batteries",
            "Analyse strength, fatigue, impact and heat",
            "Build and test prototypes, then fix what breaks",
            "Prepare parts for production with suppliers and manufacturing",
        ],
        skills=[
            ("Design", "3D CAD, tolerance analysis and drawings to ASME Y14.5"),
            ("Analysis", "Finite element, dynamics and thermal analysis, checked against test"),
            ("Processes", "Machining, sheet metal, casting, moulding and additive manufacturing"),
            ("Safety by design", "Pinch points, edges, mass and stored energy around people"),
        ],
        creds=[
            ("Mechanical engineering degree", "The usual background"),
            ("A portfolio of built hardware", "Mechanisms you designed and tested say more than a list of tools"),
            ("PE license", "Rarely needed for product design work"),
        ],
        getin="Engineers from consumer electronics, automotive, aerospace, medical devices and competition robotics are well placed. Show a design that went from sketch to tested part, including what failed and what you changed.",
        faq=[
            ("How is this different from an actuator engineer?", "Actuator engineers own the motor, transmission and sensing inside a joint. Mechanical engineers own the structure, hands and packaging around and between the joints. Small teams combine the two."),
            ("Are hands a separate specialty?", "They can be. Hands pack actuation, sensing and wiring into very little space, and some employers hire for them specifically."),
        ],
        related=["robot-actuator-engineer", "robot-manufacturing-engineer", "robot-safety-engineer"],
        sources=[Y145, ISO25785, OSHA,
                 ("NCEES PE exam: Mechanical", "https://ncees.org/exams/pe-exam/mechanical/")],
    ),
    dict(
        slug="robot-electrical-engineer", role="Robot Electrical Engineer",
        title="Humanoid Robot Electrical Engineer",
        desc="Power, circuit boards, wiring and compliance inside a humanoid robot, with related pay.",
        occ=["172071", "172072"],
        intro="Electrical engineers design the robot's nervous system and power supply: batteries, power distribution, circuit boards, motor electronics, sensor links and the harnesses that have to keep flexing at every joint.",
        do=[
            "Design circuit boards for power, motor control, sensing and compute",
            "Define power distribution, battery protection and charging",
            "Route wiring through moving joints and specify connectors",
            "Debug noise, thermal and reliability problems on real robots",
            "Prepare designs for compliance testing and production",
        ],
        skills=[
            ("Circuit design", "Schematic capture and layout, power electronics and signal integrity"),
            ("Buses", "CAN, EtherCAT, Ethernet and high-speed camera links"),
            ("Lab work", "Oscilloscopes, power analysers and careful fault finding"),
            ("Compliance", "Electromagnetic emissions (47 CFR Part 15), lithium battery transport and workmanship standards"),
        ],
        creds=[
            ("Electrical or electronics engineering degree", "The usual background"),
            ("Boards you have brought up", "Practical debugging experience is what gets tested in interviews"),
            ("IPC certification training", "Useful shared language with assembly suppliers"),
        ],
        getin="Electronics engineers from drones, electric vehicles, consumer devices and industrial automation bring the core skills. What a humanoid adds is tight space, constant movement and large, fast changes in motor current.",
        faq=[
            ("Is this the same as firmware engineering?", "No, though the two work closely. Electrical engineers own the circuits and wiring; firmware engineers own the code that runs on the microcontrollers."),
            ("Do batteries fall under this role?", "Often at smaller companies. Larger teams may have separate battery engineers for cells, packs and management electronics."),
        ],
        related=["robot-firmware-engineer", "robot-actuator-engineer", "robot-hardware-technician"],
        sources=[PART15, HAZMAT, IPC,
                 ("NCEES PE exam: Electrical and Computer", "https://ncees.org/exams/pe-exam/electrical-and-computer/")],
    ),
    dict(
        slug="robot-firmware-engineer", role="Robot Firmware Engineer",
        title="Robot Firmware and Embedded Systems Engineer",
        desc="Motor control, sensor drivers and real-time code close to the hardware, with related pay.",
        occ=["172061", "151252"],
        intro="Firmware engineers write the code that runs next to the motors and sensors. It closes control loops thousands of times a second, reports what the hardware is doing and has to behave sensibly when something goes wrong.",
        do=[
            "Write motor control, sensor and power management firmware",
            "Implement communication between joints and the main computer",
            "Bring up new boards with electrical engineers",
            "Build bootloaders, updates, logging and diagnostics",
            "Define fault detection and safe behaviour, and test it",
        ],
        skills=[
            ("Languages", "C and C++, with Python for test tooling; some teams use Rust"),
            ("Real-time systems", "Microcontrollers, interrupts, timing and real-time operating systems"),
            ("Motor control", "Field-oriented control, current loops and encoders"),
            ("Buses and debugging", "CAN, EtherCAT, SPI and I2C, with logic analysers and oscilloscopes"),
        ],
        creds=[
            ("Computer, electrical or software degree", "Common backgrounds"),
            ("Embedded projects you can explain", "Code that ran on real hardware matters more than certificates"),
            ("Functional safety knowledge", "ISO 13849 or IEC 61508 experience helps where firmware carries safety functions"),
        ],
        getin="Embedded developers from automotive, drones, industrial drives and consumer electronics can move across. Build a small motor controller end to end, measure its timing and be ready to discuss how you debugged it.",
        faq=[
            ("How is this different from robotics software?", "Firmware runs on the microcontrollers beside the hardware, with strict timing. Robotics software runs on the main computers and handles planning and behaviour."),
            ("Is control theory required?", "For motor control work, yes in practice. For drivers, communications and tooling, less so."),
        ],
        related=["robot-electrical-engineer", "robot-controls-engineer", "robotics-software-engineer"],
        sources=[ROS, A3DOCS, ISO1],
    ),
    dict(
        slug="robot-manufacturing-engineer", role="Robot Manufacturing Engineer",
        title="Humanoid Robot Manufacturing Engineer",
        desc="Taking robots from hand-built prototypes to repeatable production, with related pay.",
        occ=["172112"],
        intro="Manufacturing engineers turn a prototype that a few experts can build into a product a line can build. They design the assembly process, the tooling and the tests that show each robot works before it leaves.",
        do=[
            "Plan assembly lines, work instructions and fixtures",
            "Review designs early so they can be built and serviced",
            "Develop calibration and end-of-line tests with engineering",
            "Track defects to their cause and fix the process or the design",
            "Bring suppliers and new product versions into production",
        ],
        skills=[
            ("Process design", "Assembly sequencing, line balancing, fixtures and error proofing"),
            ("Quality", "Root cause analysis, process capability and traceability"),
            ("Electromechanical assembly", "Motors, gearboxes, harnesses, boards and batteries"),
            ("Data", "Test data, yield tracking and simple scripting"),
        ],
        creds=[
            ("Manufacturing, industrial or mechanical engineering degree", "Common backgrounds"),
            ("ASQ Six Sigma Black Belt or Certified Quality Engineer", "General process and quality credentials"),
            ("New product introduction experience", "Having taken a product from prototype to volume is directly relevant"),
        ],
        getin="People who have launched electromechanical products in automotive, electronics, appliances or medical devices know the pattern. Expect designs that still change often, and build processes that can absorb it.",
        faq=[
            ("How is this different from a deployment engineer?", "Manufacturing engineers work on how robots are built. Deployment engineers work on how finished robots are installed and used at a customer site."),
            ("Is there much hands-on work?", "Usually. Expect time on the floor building, timing and troubleshooting alongside technicians."),
        ],
        related=["robot-mechanical-engineer", "robot-hardware-technician", "robot-deployment-engineer"],
        sources=[IPC,
                 ("ASQ Six Sigma Black Belt", "https://www.asq.org/cert/six-sigma-black-belt"),
                 ("ASQ Certified Quality Engineer", "https://www.asq.org/cert/quality-engineer"),
                 HAZMAT],
    ),
]
