STATS = ["151241", "499021"]

TIERS = ("Uptime Institute Tier Classification System", "https://uptimeinstitute.com/tiers")
UPTIME_ED = ("Uptime Institute: accredited training courses", "https://uptimeinstitute.com/education")
TIA942 = ("TIA-942 data centre standard", "https://tiaonline.org/products-and-services/tia942certification/")
BICSI = ("BICSI certification types", "https://www.bicsi.org/certifications/certification-types")
ASHRAE = ("ASHRAE data center resources", "https://www.ashrae.org/technical-resources/bookstore/datacom-series")
NFPA70E = ("NFPA 70E: electrical safety in the workplace", "https://www.nfpa.org/codes-and-standards/nfpa-70e-standard-development/70e")
NFPA70 = ("NFPA 70: National Electrical Code", "https://www.nfpa.org/codes-and-standards/nfpa-70-standard-development/70")
NFPA75 = ("NFPA 75: fire protection of information technology equipment", "https://www.nfpa.org/codes-and-standards/nfpa-75-standard-development/75")
LOTO = ("OSHA 1910.147: control of hazardous energy", "https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147")
EPA608 = ("EPA Section 608: refrigerant technician certification", "https://www.epa.gov/section608")
PE = ("NCEES PE exam", "https://ncees.org/exams/pe-exam/")

GUIDES = [
    dict(
        slug="data-center-technician", role="Data Center Technician",
        title="Data Center Technician",
        desc="Racking, cabling and fixing hardware: the usual first job in a data center, with related pay.",
        occ=["151231", "151244"],
        intro="Data center technicians keep the IT equipment in the hall working: they install servers and network gear, run cables, swap failed parts and follow change procedures. It is one of the more accessible ways into the industry.",
        do=[
            "Rack, stack and cable servers, storage and network equipment",
            "Replace failed drives, memory, power supplies and optics",
            "Work tickets and follow approved change procedures",
            "Check environmental readings and report anything unusual",
            "Keep asset and cabling records accurate",
        ],
        skills=[
            ("Hardware", "Server components, out-of-band management, firmware updates"),
            ("Cabling", "Copper and fibre handling, labelling and basic testing"),
            ("Systems", "Comfort with the Linux command line and network basics"),
            ("Habits", "Careful, documented work where the wrong cable matters"),
        ],
        creds=[
            ("CompTIA Server+", "A vendor-neutral server certification"),
            ("BICSI Installer or Technician", "Recognised for structured cabling work"),
            ("Two-year IT or electronics program, or military technical training", "Common routes in"),
        ],
        getin="Help desk, field service, cabling and military electronics experience transfer well. Be ready to describe how you would troubleshoot a server that will not power on, step by step.",
        faq=[
            ("Is a degree required?", "Often not. Practical hardware and troubleshooting ability and a clean approach to procedures carry a lot of weight."),
            ("What are the physical demands?", "Lifting equipment, long periods standing, loud halls and, at many sites, shift or on-call work."),
        ],
        related=["critical-facilities-technician", "data-center-network-engineer", "data-center-facility-manager"],
        sources=[("CompTIA Server+", "https://www.comptia.org/en-us/certifications/server/"), BICSI],
    ),
    dict(
        slug="critical-facilities-technician", role="Critical Facilities Technician",
        title="Critical Facilities Technician",
        desc="Power and cooling operations: UPS, generators, switchgear and chillers.",
        occ=["499021", "472111"],
        intro="Critical facilities technicians look after the power and cooling that the IT load depends on. Most of the work is planned maintenance and rounds; the test of the job is what you do when a utility feed drops or a cooling unit fails.",
        do=[
            "Monitor building management and electrical power monitoring systems",
            "Maintain UPS, batteries, generators, switchgear and power distribution",
            "Maintain chillers, pumps, air handlers and liquid cooling loops",
            "Write and follow methods of procedure and emergency procedures",
            "Escort and check vendor work on live systems",
        ],
        skills=[
            ("Electrical", "One-line diagrams, transfer schemes, lockout/tagout and arc flash safety"),
            ("Mechanical", "Refrigeration cycle, chilled water, controls"),
            ("Operations", "Change control, incident response and shift handover"),
            ("Documentation", "Maintenance records that stand up in a review"),
        ],
        creds=[
            ("Electrician or HVAC apprenticeship, or Navy engineering experience", "Typical backgrounds"),
            ("EPA Section 608 certification", "Required to service equipment containing regulated refrigerants"),
            ("State or local electrical license", "Needed for some electrical work, depending on where you are"),
            ("NFPA 70E training", "Electrical safety training expected around energised equipment"),
        ],
        getin="Electricians, HVAC mechanics, stationary engineers, plant operators and Navy veterans are all well placed. Learn the other half: an electrician should study cooling, and an HVAC technician should study UPS and switchgear.",
        faq=[
            ("What makes it different from building maintenance?", "Equipment has redundancy that must be preserved during work, and a procedural mistake can drop customer load."),
            ("Why two pay rows?", "People enter from both mechanical and electrical trades, and job descriptions lean one way or the other."),
        ],
        related=["data-center-electrical-engineer", "data-center-mechanical-engineer", "data-center-facility-manager"],
        sources=[EPA608, NFPA70E, LOTO],
    ),
    dict(
        slug="data-center-electrical-engineer", role="Data Center Electrical Engineer",
        title="Data Center Electrical Engineer",
        desc="Designing utility connections, backup power and distribution for high-density loads.",
        occ=["172071"],
        intro="Electrical engineers design the path from the utility connection to the rack: substations, medium-voltage distribution, generators, UPS and the protection that ties them together. High rack densities and long utility lead times make those choices consequential.",
        do=[
            "Design medium and low voltage distribution and backup power",
            "Run load flow, short circuit, coordination and arc flash studies",
            "Specify switchgear, transformers, UPS and generators",
            "Review submittals and witness factory and site testing",
            "Work with the utility on capacity and interconnection",
        ],
        skills=[
            ("Power design", "Redundancy topologies such as N+1 and 2N, grounding, protection"),
            ("Software", "ETAP or SKM, AutoCAD, Revit"),
            ("Codes", "National Electrical Code and NFPA 70E"),
            ("Commissioning", "Test scripts through to integrated systems testing"),
        ],
        creds=[
            ("Electrical engineering degree", "The standard background"),
            ("PE license", "Needed to stamp designs"),
            ("Uptime Institute Accredited Tier Designer", "Training focused on designing to the Tier standard"),
        ],
        getin="Engineers from utilities, industrial plants, hospitals and consulting MEP firms have the core skills. Study how redundancy is maintained during maintenance, which is where data center design differs most.",
        faq=[
            ("What is a Tier rating?", "Uptime Institute's classification of site infrastructure into four Tiers according to the redundancy and maintainability it provides."),
            ("Design firm or owner?", "Design firms produce the drawings; owners and operators set requirements, review designs and live with the results."),
        ],
        related=["data-center-mechanical-engineer", "data-center-commissioning-engineer", "data-center-construction-manager"],
        sources=[TIERS, UPTIME_ED, NFPA70, PE],
    ),
    dict(
        slug="data-center-mechanical-engineer", role="Data Center Cooling Engineer",
        title="Data Center Mechanical and Cooling Engineer",
        desc="Air and liquid cooling design for data halls, and what related roles pay.",
        occ=["172141"],
        intro="Mechanical engineers remove the heat. As chips draw more power, many designs add direct-to-chip or immersion liquid cooling alongside air, which changes piping, controls, water treatment and maintenance.",
        do=[
            "Design chilled water, condenser water, air and liquid cooling systems",
            "Model airflow and thermal performance",
            "Select chillers, coolers, pumps, coolant distribution units and controls",
            "Weigh energy and water use against reliability and cost",
            "Support commissioning and diagnose hot spots",
        ],
        skills=[
            ("Thermal", "Heat transfer, psychrometrics, fluid flow"),
            ("Standards", "ASHRAE thermal guidelines for data processing environments"),
            ("Tools", "Computational fluid dynamics, Revit, hydraulic modelling"),
            ("Efficiency", "Power usage effectiveness (PUE) and water usage effectiveness (WUE)"),
        ],
        creds=[
            ("Mechanical engineering degree", "The standard background"),
            ("PE license", "Needed to stamp designs"),
            ("Commissioning or central plant experience", "Shows you know how systems behave, not only how they are drawn"),
        ],
        getin="HVAC design, district energy, process cooling and semiconductor facilities work all transfer. Learn liquid cooling specifics: coolant quality, leak detection and what happens in the first minute after a pump stops.",
        faq=[
            ("Is air cooling going away?", "No. Many halls combine the two, with liquid serving the densest racks and air handling the rest."),
            ("What is PUE?", "Total facility energy divided by IT equipment energy. Closer to 1.0 means less overhead."),
        ],
        related=["data-center-electrical-engineer", "critical-facilities-technician", "data-center-commissioning-engineer"],
        sources=[ASHRAE, TIERS, PE],
    ),
    dict(
        slug="data-center-network-engineer", role="Data Center Network Engineer",
        title="Data Center Network Engineer",
        desc="Fabrics, routing and automation inside and between data centers.",
        occ=["151241", "151244"],
        intro="Network engineers design and run the fabric that connects servers to each other and to the outside world. Large AI clusters have made low-loss, high-bandwidth network design a specialty of its own.",
        do=[
            "Design leaf-spine fabrics and inter-site links",
            "Configure routing, overlays and network security",
            "Automate provisioning and configuration checks",
            "Plan capacity and optics",
            "Troubleshoot performance and outages",
        ],
        skills=[
            ("Protocols", "TCP/IP, BGP, EVPN-VXLAN"),
            ("High performance", "InfiniBand and RDMA over Converged Ethernet (RoCE)"),
            ("Automation", "Python, Ansible, Git and streaming telemetry"),
            ("Physical layer", "Fibre types, transceivers and cable plant design"),
        ],
        creds=[
            ("Cisco data center certifications (CCNP or CCIE Data Center)", "Well-known vendor track"),
            ("Vendor certifications from other network makers", "Useful where that equipment is used"),
            ("Degree in computer science or networking, or equivalent experience", "Both are common"),
        ],
        getin="Enterprise and service provider network engineers are most of the way there. Build a virtual leaf-spine lab, automate it, and be able to explain how you would find a slow link in a large fabric.",
        faq=[
            ("How is this different from enterprise networking?", "Far more east-west traffic, higher link speeds, heavy automation and less tolerance for manual changes."),
            ("Do I need to code?", "Usually, yes. Scripting to configure and verify many devices is part of the job."),
        ],
        related=["data-center-technician", "data-center-facility-manager", "data-center-electrical-engineer"],
        sources=[("Cisco data center certifications", "https://www.cisco.com/site/us/en/learn/training-certifications/certifications/datacenter/index.html"), TIA942, BICSI],
    ),
    dict(
        slug="data-center-commissioning-engineer", role="Commissioning Engineer",
        title="Data Center Commissioning Engineer",
        desc="Proving that power and cooling work before the load arrives.",
        occ=["172071", "172141"],
        intro="Commissioning engineers prove that a facility performs as designed, including when things fail. They plan the tests, run them and keep the issues list honest while the schedule pushes the other way.",
        do=[
            "Review designs for testability and write commissioning plans",
            "Witness factory tests and check deliveries and installation",
            "Run functional tests and load bank tests",
            "Lead integrated systems testing, including simulated utility failure",
            "Track defects to closure and hand over to operations",
        ],
        skills=[
            ("Systems", "Electrical distribution, UPS, generators, cooling and controls together"),
            ("Testing", "Test scripts, load banks, power quality and thermal measurement"),
            ("Safety", "Energised work planning and lockout/tagout"),
            ("Coordination", "Running a room of vendors and contractors during a test"),
        ],
        creds=[
            ("Engineering degree or strong field background", "Both routes are used"),
            ("PE license", "Useful on the consulting side"),
            ("Commissioning certification from a recognised body", "Several exist; check which one the employer or project asks for"),
        ],
        getin="Controls technicians, electrical testing technicians, facility operators and design engineers all move into commissioning. Travel to construction sites is often part of the deal.",
        faq=[
            ("What is integrated systems testing?", "The final stage where all systems are tested together under load, including failures, to confirm the facility rides through them."),
            ("Why two pay rows?", "Commissioning teams are staffed by both electrical and mechanical engineers."),
        ],
        related=["data-center-electrical-engineer", "data-center-mechanical-engineer", "data-center-construction-manager"],
        sources=[TIERS, NFPA70E, LOTO],
    ),
    dict(
        slug="data-center-facility-manager", role="Data Center Facility Manager",
        title="Data Center Facility Manager",
        desc="Running a site: uptime, staff, vendors, budget and safety.",
        occ=["113013", "113021"],
        intro="The facility manager answers for a site that has to stay up. That means people, procedures, maintenance contracts, capacity, budget and safety, and a calm account of what happened when something goes wrong.",
        do=[
            "Lead operations and maintenance teams across shifts",
            "Own maintenance strategy, procedures and change approval",
            "Manage vendors, spares and budgets",
            "Plan power, space and cooling capacity",
            "Run incident reviews and drills and report to customers or leadership",
        ],
        skills=[
            ("Technical", "Enough electrical and mechanical depth to challenge a method of procedure"),
            ("Management", "Rostering, coaching, budgets and vendor performance"),
            ("Risk", "Change control, root cause analysis and emergency planning"),
            ("Compliance", "Electrical safety, fire protection, environmental permits for generators"),
        ],
        creds=[
            ("Critical facilities or engineering operations experience", "The usual requirement"),
            ("IFMA Certified Facility Manager (CFM)", "General facility management credential"),
            ("Uptime Institute Accredited Operations Specialist", "Training focused on data center operations"),
        ],
        getin="Most managers come up through critical facilities technician and shift lead roles, or from plant, hospital and military engineering management.",
        faq=[
            ("Which pay row applies?", "Site roles focused on the building and its plant are closest to facilities managers. Roles that also run the IT operation are closer to computer and information systems managers."),
            ("Is it on call?", "Expect to be reachable for incidents."),
        ],
        related=["critical-facilities-technician", "data-center-construction-manager", "data-center-technician"],
        sources=[("IFMA credentials", "https://www.ifma.org/credentials/professional-development-credentials/"), UPTIME_ED, NFPA75],
    ),
    dict(
        slug="data-center-construction-manager", role="Data Center Construction Manager",
        title="Data Center Construction Manager",
        desc="Building data halls: sequencing, long-lead equipment and safety.",
        occ=["119021"],
        intro="Construction managers turn designs into operating halls. The building shell is the simpler part; most of the cost and risk sits in electrical and mechanical systems and in the equipment that takes a long time to arrive.",
        do=[
            "Plan and sequence civil, structural, electrical and mechanical work",
            "Manage general contractors and trade partners",
            "Track switchgear, transformers, generators and chillers from order to site",
            "Hold safety and quality standards under schedule pressure",
            "Coordinate energisation and commissioning with utility and operations",
        ],
        skills=[
            ("Planning", "Primavera P6, Procore or similar, look-ahead scheduling"),
            ("MEP", "How electrical and mechanical systems are installed and tested"),
            ("Commercial", "Contracts, change orders and cost control"),
            ("Safety", "Electrical safety and lockout/tagout once systems are live"),
        ],
        creds=[
            ("Construction management or engineering degree", "Common background"),
            ("Certified Construction Manager (CMAA)", "A recognised construction management certification"),
            ("PMP (Project Management Institute)", "A common project management certification"),
        ],
        getin="Experience on hospitals, laboratories, semiconductor plants and industrial projects transfers well because they are MEP-heavy too. Learn the commissioning stages so that your schedule leaves room for them.",
        faq=[
            ("Do I need data center experience?", "Helpful but not always required. Mission-critical or MEP-heavy project experience is the closest substitute."),
            ("What usually drives the schedule?", "Often utility power availability and long-lead electrical equipment. Confirm both early."),
        ],
        related=["data-center-commissioning-engineer", "data-center-electrical-engineer", "data-center-facility-manager"],
        sources=[("CMAA Certified Construction Manager", "https://www.cmaanet.org/certification/ccm"),
                 ("PMI: Project Management Professional", "https://www.pmi.org/certifications/project-management-pmp"), LOTO],
    ),
]
