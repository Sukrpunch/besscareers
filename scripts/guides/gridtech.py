STATS = ["172071", "499051"]

O2023 = ("FERC explainer: Order No. 2023 on generator interconnection", "https://www.ferc.gov/explainer-interconnection-final-rule")
O1920 = ("FERC explainer: Order No. 1920 on transmission planning", "https://www.ferc.gov/explainer-transmission-planning-and-cost-allocation-final-rule")
O2222 = ("FERC explainer: Order No. 2222 on distributed energy resources",
         "https://www.ferc.gov/ferc-order-no-2222-explainer-facilitating-participation-electricity-markets-distributed-energy")
NERC = ("NERC Reliability Standards", "https://www.nerc.com/standards/reliability-standards")
CIP = ("NERC Critical Infrastructure Protection (CIP) standards", "https://www.nerc.com/standards/reliability-standards/cip")
SOC = ("NERC System Operator Certification", "https://www.nerc.com/programs/system-operator-certification--credential-maintenance")
IEEE1547 = ("IEEE 1547: interconnection of distributed energy resources", "https://standards.ieee.org/ieee/1547/5915/")
IEEE2800 = ("IEEE 2800: interconnection of inverter-based resources to transmission", "https://standards.ieee.org/ieee/2800/10453/")
IEC61850 = ("IEC 61850: communication networks and systems for power utility automation", "https://webstore.iec.ch/en/publication/6028")
DNP3 = ("IEEE 1815 (DNP3)", "https://standards.ieee.org/ieee/1815/5414/")
OSHA269 = ("OSHA 1910.269: electric power generation, transmission and distribution",
           "https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.269")
NCEES = ("NCEES PE exam: Electrical and Computer", "https://ncees.org/exams/pe-exam/electrical-and-computer/")
NETA = ("NETA certification for electrical testing technicians", "https://www.netaworld.org/certification")

GUIDES = [
    dict(
        slug="transmission-planning-engineer", role="Transmission Planning Engineer",
        title="Transmission Planning Engineer",
        desc="How planners decide what the grid needs to build, what related occupations pay, and how to get in.",
        occ=["172071"],
        intro="Transmission planners study how the grid will behave years from now and say what has to be built or changed to keep it reliable and affordable. The answers turn into capital plans, regulatory filings and arguments about who pays.",
        do=[
            "Build and maintain power flow, short-circuit and dynamic models",
            "Run reliability studies against NERC transmission planning criteria",
            "Develop and compare transmission solutions, including non-wires options",
            "Study load growth, retirements and new generation scenarios",
            "Explain results to stakeholders and in regulatory proceedings",
        ],
        skills=[
            ("Power systems", "Load flow, contingency analysis, voltage and transient stability"),
            ("Software", "PSS/E, PowerWorld, TARA and scripting in Python"),
            ("Standards", "NERC TPL planning standards and your region's planning criteria"),
            ("Policy", "FERC Order No. 1920 long-term regional planning and cost allocation"),
        ],
        creds=[
            ("Electrical engineering degree, power systems focus", "The standard background"),
            ("PE license", "Often expected for senior planning roles"),
            ("Experience with utility or RTO study processes", "Knowing how a study becomes a project"),
        ],
        getin="Graduates and engineers from distribution, protection or consulting can move into planning by getting hands-on with a power flow tool. Python for automating studies is a practical way to stand out.",
        faq=[
            ("Who employs transmission planners?", "Utilities, regional transmission organisations and independent system operators, consultancies, and developers."),
            ("Is a master's degree needed?", "Not always. It helps for stability and modelling work, but study experience counts for a great deal."),
        ],
        related=["interconnection-engineer", "power-electronics-engineer", "protection-control-engineer"],
        sources=[O1920, NERC, NCEES],
    ),
    dict(
        slug="interconnection-engineer", role="Interconnection Engineer",
        title="Grid Interconnection Engineer",
        desc="Taking new generation, storage and large loads through the interconnection queue.",
        occ=["172071"],
        intro="Interconnection engineers work out what it takes to connect a new resource or large load to the grid, and shepherd it through the study process. They work for developers, utilities and grid operators, each looking at the same project from a different side.",
        do=[
            "Prepare and check interconnection applications and technical data",
            "Run or review feasibility, system impact and facilities studies",
            "Validate plant models supplied by inverter and equipment makers",
            "Estimate and dispute network upgrade costs",
            "Negotiate requirements through to the interconnection agreement and energisation",
        ],
        skills=[
            ("Studies", "Power flow, short circuit, stability and electromagnetic transient basics"),
            ("Software", "PSS/E, PSCAD, TSAT or PowerFactory"),
            ("Rules", "FERC Order No. 2023 cluster studies and the tariff of each region"),
            ("Standards", "IEEE 2800 for inverter-based plants, IEEE 1547 for distributed resources"),
        ],
        creds=[
            ("Electrical engineering degree", "Expected for technical study roles"),
            ("PE license", "Needed to stamp designs and studies where required"),
            ("Queue experience in a specific market", "Each region runs differently and that knowledge is valued"),
        ],
        getin="Transmission planning, substation design and protection are natural routes. Non-engineers can enter on the project management side of interconnection by learning one region's tariff and timeline well.",
        faq=[
            ("What changed with Order No. 2023?", "Among other things, it moved transmission providers to studying requests in clusters instead of one at a time. Check your region's own tariff for how it applies it."),
            ("Do large loads use the same queue?", "Generator interconnection rules and large load connection are handled differently. FERC opened proceedings on large loads, including orders to regional grid operators in June 2026."),
        ],
        related=["transmission-planning-engineer", "grid-project-manager", "protection-control-engineer"],
        sources=[O2023, IEEE2800, IEEE1547,
                 ("FERC: action on large load integration (June 2026)",
                  "https://www.ferc.gov/news-events/news/ferc-launches-aggressive-targeted-action-speed-large-load-integration")],
    ),
    dict(
        slug="protection-control-engineer", role="Protection and Control Engineer",
        title="Protection and Control Engineer",
        desc="Relays, settings, substation communications and event analysis: the work that keeps faults from spreading.",
        occ=["172071", "172072"],
        intro="Protection and control engineers design the systems that detect a fault and disconnect it in a fraction of a second, without tripping the parts that should stay on. Inverter-based generation changes how faults look, which adds to the challenge.",
        do=[
            "Calculate and issue relay settings and check coordination",
            "Design protection and control schemes and drawings for substations",
            "Analyse disturbance records after a trip",
            "Configure relay and SCADA communications and manage device access",
            "Support testing and commissioning in the field",
            "Keep protection maintenance evidence in line with NERC requirements",
        ],
        skills=[
            ("Protection", "Distance, differential and overcurrent elements; fault calculations"),
            ("Software", "ASPEN OneLiner or CAPE, and relay vendors' configuration tools"),
            ("Communications", "IEC 61850, GOOSE messaging and DNP3"),
            ("Compliance", "NERC PRC standards, plus CIP requirements for cyber systems"),
        ],
        creds=[
            ("Electrical or electronics engineering degree", "The usual background"),
            ("PE license", "Commonly sought for engineers approving settings and drawings"),
            ("Relay manufacturer training", "Practical and well regarded"),
            ("GIAC Global Industrial Cyber Security Professional (GICSP)", "Useful for substation automation and SCADA work"),
        ],
        getin="Start in substation design, relay testing or commissioning. Being able to read a three-line diagram and explain an event record goes a long way in interviews.",
        faq=[
            ("Is this office or field work?", "Both. Settings and design are desk work; commissioning and fault investigation put you in substations."),
            ("Why do inverters matter here?", "Wind, solar and batteries limit fault current and behave according to control software, so traditional assumptions in relay settings need to be checked."),
        ],
        related=["grid-software-engineer", "substation-technician", "transmission-planning-engineer"],
        sources=[NERC, CIP, IEC61850, DNP3,
                 ("GIAC GICSP", "https://www.giac.org/certifications/global-industrial-cyber-security-professional-gicsp/")],
    ),
    dict(
        slug="power-electronics-engineer", role="Power Electronics Engineer",
        title="Power Electronics and Inverter Engineer",
        desc="HVDC, STATCOMs and grid-scale inverters: design work and related pay.",
        occ=["172071", "172072"],
        intro="Power electronics engineers design the converters behind HVDC links, STATCOMs and the inverters that connect solar, wind and batteries. How their control software responds affects how the grid behaves.",
        do=[
            "Design converter topologies, gate drives, filters and thermal systems",
            "Develop control loops, including grid-following and grid-forming behaviour",
            "Simulate in electromagnetic transient tools and test in hardware-in-the-loop",
            "Run compliance testing against interconnection standards",
            "Support utilities with validated models and event analysis",
        ],
        skills=[
            ("Circuits and devices", "IGBT and silicon carbide devices, magnetics, protection of the converter itself"),
            ("Controls", "Current and voltage loops, phase-locked loops, grid-forming methods"),
            ("Tools", "PSCAD, MATLAB and Simulink, PLECS, real-time simulators"),
            ("Standards", "IEEE 2800 and IEEE 1547"),
        ],
        creds=[
            ("Electrical or electronics engineering degree", "Graduate study is common in converter design"),
            ("Firmware and hardware-in-the-loop experience", "Shows you can take a design past simulation"),
            ("PE license", "Less often required in product design than in utility roles"),
        ],
        getin="Engineers from motor drives, electric vehicles, industrial power supplies and aerospace power have directly useful experience. Add the grid side: ride-through, reactive power and plant-level control.",
        faq=[
            ("What does grid-forming mean?", "An inverter that sets its own voltage and frequency reference and supports the grid, instead of only following the existing waveform."),
            ("Product company or utility?", "Manufacturers design the hardware and controls; utilities and consultancies specify, model and check them."),
        ],
        related=["interconnection-engineer", "transmission-planning-engineer", "grid-software-engineer"],
        sources=[IEEE2800, IEEE1547, O2023],
    ),
    dict(
        slug="grid-software-engineer", role="Grid Software Engineer",
        title="Grid Software Engineer",
        desc="Control room, DERMS and forecasting software for a changing grid.",
        occ=["151252", "152051"],
        intro="Grid software engineers build the systems that forecast demand, manage distributed resources, run markets and help operators decide. Mistakes can have physical consequences, so reliability and security carry more weight than in many software jobs.",
        do=[
            "Build services for SCADA, EMS, ADMS or DERMS platforms",
            "Process meter, sensor and weather data at scale",
            "Develop load and generation forecasts and optimisation models",
            "Integrate with utility systems and industry data models",
            "Meet security requirements for systems near grid operations",
        ],
        skills=[
            ("Programming", "Python, Java, C++ or C#, and SQL"),
            ("Data", "Time series storage, streaming pipelines and forecasting methods"),
            ("Domain", "Network models, the Common Information Model, DNP3 and IEEE 2030.5"),
            ("Policy", "FERC Order No. 2222 opened wholesale markets to aggregated distributed resources"),
        ],
        creds=[
            ("Computer science, engineering or mathematics degree", "Common, though strong portfolios count"),
            ("Experience with reliable production systems", "Testing, monitoring and incident response"),
            ("Security awareness for operational technology", "Important wherever software touches control systems"),
        ],
        getin="Software engineers do not need a power degree. Learn what a feeder, a substation and a dispatch interval are, and build something with public grid data.",
        faq=[
            ("What are DERMS and ADMS?", "A distributed energy resource management system coordinates resources such as rooftop solar and batteries; an advanced distribution management system helps operate the distribution network."),
            ("Why is there a data scientist row?", "Forecasting and analytics roles are often closer to data science than to general software development."),
        ],
        related=["protection-control-engineer", "power-electronics-engineer", "power-system-operator"],
        sources=[O2222, CIP],
    ),
    dict(
        slug="power-system-operator", role="Power System Operator",
        title="Power System Operator",
        desc="Running the grid in real time: NERC certification, shift work and related pay.",
        occ=["518012"],
        intro="System operators keep supply, demand, voltages and line loadings within limits around the clock. They switch equipment, direct generation and respond when something trips.",
        do=[
            "Monitor the system through SCADA and energy management tools",
            "Issue switching orders and clearances for field crews",
            "Balance generation and load and manage congestion",
            "Respond to outages and restore service following procedures",
            "Log actions and hand over cleanly between shifts",
        ],
        skills=[
            ("System knowledge", "Power flow, voltage control, frequency response and restoration"),
            ("Standards", "NERC operating standards and local operating procedures"),
            ("Communication", "Precise three-part communication"),
            ("Composure", "Prioritising many alarms at once"),
        ],
        creds=[
            ("NERC System Operator Certification", "Required under NERC standard PER-003 for operators at reliability coordinators, balancing authorities and transmission operators"),
            ("Line, substation or plant experience", "A common way into operator training"),
            ("Technical associate or bachelor's degree", "Useful; requirements vary by employer"),
        ],
        getin="Lineworkers, substation and plant operators, military technicians and engineers all move into control rooms. Ask employers about their trainee operator classes, and study for the NERC exam that matches the desk.",
        faq=[
            ("Do distribution operators need NERC certification?", "The NERC requirement is aimed at bulk system operating roles. Distribution control rooms often use employer qualification programs instead."),
            ("What are the hours like?", "Control rooms run continuously, so expect rotating shifts."),
        ],
        related=["substation-technician", "transmission-planning-engineer", "grid-software-engineer"],
        sources=[SOC, ("NERC PER-003: operating personnel credentials", "https://www.nerc.com/globalassets/standards/reliability-standards/per/per-003-2.pdf")],
    ),
    dict(
        slug="substation-technician", role="Substation Technician",
        title="Substation and Relay Technician",
        desc="Testing, maintaining and commissioning the equipment inside substations.",
        occ=["492095", "173023"],
        intro="Substation technicians install, test and repair transformers, breakers, relays, batteries and control wiring. It is hands-on work with serious electrical hazards and clear procedures.",
        do=[
            "Inspect and maintain breakers, transformers, switches and battery systems",
            "Test relays and control circuits and compare results with settings",
            "Troubleshoot alarms and failed equipment",
            "Commission new bays and upgrades with engineers",
            "Record test data and follow switching and tagging rules",
        ],
        skills=[
            ("Electrical", "Schematics, wiring diagrams, AC and DC control circuits"),
            ("Test sets", "Relay test sets, insulation resistance, contact resistance and power factor testing"),
            ("Safety", "OSHA 1910.269 work practices, grounding and arc flash protection"),
            ("Documentation", "Accurate as-found and as-left records"),
        ],
        creds=[
            ("Apprenticeship or two-year electrical technology program", "The usual routes in"),
            ("NETA certified technician", "Levelled certification for electrical testing"),
            ("Driver's license and ability to travel", "Substations are spread out"),
        ],
        getin="Utility and contractor apprenticeships, military electrical ratings and industrial electrician experience all transfer. Testing firms hire junior technicians and train them toward certification.",
        faq=[
            ("Relay technician or substation electrician?", "Relay technicians concentrate on protection and control; substation electricians on high-voltage equipment. Some employers combine them."),
            ("Can this lead to engineering?", "Yes. Field experience is valuable in protection, commissioning and operations, with further study for engineering titles."),
        ],
        related=["protection-control-engineer", "power-system-operator", "grid-project-manager"],
        sources=[OSHA269, NETA, ("Apprenticeship.gov", "https://www.apprenticeship.gov/")],
    ),
    dict(
        slug="grid-project-manager", role="Transmission Project Manager",
        title="Transmission and Substation Project Manager",
        desc="Routing, permitting, long-lead equipment and outages: delivering grid projects.",
        occ=["131082", "119021"],
        intro="Grid project managers deliver lines and substations. The engineering is often well understood; land, permits, transformer lead times and outage windows are what move the date.",
        do=[
            "Own scope, schedule and budget from siting to energisation",
            "Coordinate routing, land rights, environmental review and state approvals",
            "Order transformers, breakers and conductor early",
            "Plan outages with system operations",
            "Manage design consultants and construction contractors",
        ],
        skills=[
            ("Planning", "Primavera P6 or Microsoft Project, earned value and change control"),
            ("Construction", "Substation and line construction sequencing and safety"),
            ("Approvals", "State siting, permitting and public engagement"),
            ("Contracts", "EPC and unit-price contracting, supplier management"),
        ],
        creds=[
            ("PMP (Project Management Institute)", "A common project management certification"),
            ("Engineering or construction management degree", "Common background"),
            ("Certified Construction Manager (CMAA)", "Useful on construction-heavy roles"),
        ],
        getin="Project managers from heavy civil, pipeline, telecom and power generation can move over. Learn how outages are scheduled and why interconnection and permitting set the critical path.",
        faq=[
            ("Do I need to be an engineer?", "Not necessarily. You need to follow the engineering well enough to see risk early."),
            ("Why two pay rows?", "The work overlaps both project management and construction management."),
        ],
        related=["interconnection-engineer", "transmission-planning-engineer", "substation-technician"],
        sources=[("PMI: Project Management Professional", "https://www.pmi.org/certifications/project-management-pmp"),
                 ("CMAA Certified Construction Manager", "https://www.cmaanet.org/certification/ccm"), O1920],
    ),
]
