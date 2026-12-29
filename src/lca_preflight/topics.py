"""Word lists used by the study checks. Extending a list here needs no other change."""

from __future__ import annotations

import re

# (topic, rule ID, pattern, when it matters)
TOPICS: tuple[tuple[str, str, str, str], ...] = (
    (
        "the goal of the study",
        "GS-01",
        r"\bgoals?\b|\bobjectives?\b|\baims?\b|\bpurpose\b|intended (application|audience|use)",
        "",
    ),
    ("the functional unit", "GS-02", r"functional units?|declared units?", ""),
    ("the reference flow", "GS-02", r"reference flows?", ""),
    ("the modelling approach (attributional or consequential)", "GS-06", r"attributional|consequential", ""),
    (
        "the system boundary",
        "SB-01",
        r"system boundar|boundar(y|ies) of the (system|study)"
        r"|cradle[- ]to[- ](gate|grave|cradle)|gate[- ]to[- ](gate|grave)",
        "",
    ),
    (
        "exclusions or cut-off rules",
        "SB-02",
        r"cut[- ]?off|exclu(d|sion)|omitt?ed|not (included|considered|covered)",
        "",
    ),
    (
        "the time, place or technology coverage of the data",
        "SB-03",
        r"temporal|geograph|technolog\w{0,20} (coverage|representativ)|reference year|representativ",
        "",
    ),
    (
        "data sources",
        "LI-01",
        r"\bdata ?bases?\b|ecoinvent|primary data|secondary data"
        r"|data (were|was) (collected|measured|obtained|taken)|data sources?",
        "",
    ),
    ("data quality", "LI-02", r"data quality|representativ|plausib|uncertaint", ""),
    ("assumptions, estimates or proxy data", "LI-03", r"assum|estimat|\bprox(y|ies)\b|data gaps?|missing data", ""),
    (
        "allocation or other handling of multifunctionality",
        "LI-04",
        r"allocat|system expansion|substitution|co-?products?|multi-?functional",
        "matters only if a process has more than one product or function",
    ),
    (
        "recycling or end of life",
        "LI-05",
        r"recycl|end[- ]of[- ]life|recover|incinerat|landfill|disposal",
        "matters only if materials or energy are recycled, recovered or disposed of",
    ),
    (
        "how electricity is modelled",
        "LI-06",
        r"electricity|grid mix|energy mix|power (mix|supply)",
        "matters only if electricity is used",
    ),
    (
        "biogenic carbon or land-use change",
        "LI-07",
        r"biogenic|carbon storage|stored carbon|sequest|land[- ]use change",
        "matters only for biomass, land use or stored carbon",
    ),
    (
        "impact categories",
        "IA-01",
        r"impact categor|climate change|global warming|eutrophication|acidification|toxicity"
        r"|water (use|scarcity)|resource (use|depletion)",
        "",
    ),
    (
        "the impact assessment method or characterisation factors",
        "IA-02",
        r"characteri[sz]ation|impact assessment method|\bGWP|\bIPCC\b|ReCiPe|\bCML\b|TRACI|Environmental Footprint",
        "",
    ),
    ("main contributors or hotspots", "IN-01", r"contribut|hot ?spots?|dominant|dominat|largest share|main driver", ""),
    ("sensitivity analysis", "IN-02", r"sensitivity|scenario analys", ""),
    ("uncertainty", "IN-02", r"uncertaint|monte carlo", ""),
    ("a completeness or consistency check", "IN-04", r"completeness|consistency check", ""),
    ("limitations", "IN-05", r"limitations?\b|\bcaveats?\b", ""),
    (
        "data or supplement availability",
        "RC-04",
        r"data availab|available (in|as|from|at|on)|supplement|supporting information|repository|appendix",
        "",
    ),
)

# The rule a missing version belongs to: data, or the means to repeat the study. Methods fall under IA-01.
VERSION_RULES = {
    "ecoinvent": "LI-01",
    "Agribalyse": "LI-01",
    "Agri-footprint": "LI-01",
    "EXIOBASE": "LI-01",
    "GaBi": "LI-01",
    "USLCI": "LI-01",
    "ELCD": "LI-01",
    "SimaPro": "RC-01",
    "openLCA": "RC-01",
    "Brightway": "RC-01",
    "Umberto": "RC-01",
}

# Names that need a version or a year to be traceable. Case matters for ReCiPe, CML and TRACI.
SOURCES: tuple[tuple[str, str, int], ...] = (
    ("ecoinvent", r"\becoinvent\b", re.IGNORECASE),
    ("Agribalyse", r"\bagribalyse\b", re.IGNORECASE),
    ("Agri-footprint", r"\bagri-?footprint\b", re.IGNORECASE),
    ("EXIOBASE", r"\bexiobase\b", re.IGNORECASE),
    ("GaBi", r"\bGaBi\b", 0),
    ("USLCI", r"\bUSLCI\b", 0),
    ("ELCD", r"\bELCD\b", 0),
    ("ReCiPe", r"\bReCiPe\b", 0),
    ("CML", r"\bCML(?:-IA)?\b", 0),
    ("TRACI", r"\bTRACI\b", 0),
    ("IMPACT World+", r"\bIMPACT World ?\+", re.IGNORECASE),
    ("Environmental Footprint", r"\bEnvironmental Footprint\b", 0),
    ("SimaPro", r"\bSimaPro\b", re.IGNORECASE),
    ("openLCA", r"\bopenLCA\b", re.IGNORECASE),
    ("Brightway", r"\bBrightway\b", re.IGNORECASE),
    ("Umberto", r"\bUmberto\b", 0),
)

IMPACT_WORDS = re.compile(r"\b(CO2|CO₂|emissions?|impacts?|footprint|results?|warming|climate)\b", re.IGNORECASE)

# Words after "per" that describe a factor, not the basis of a result.
FACTOR_BASES = frozenset(
    {"cent", "capita"}  # per cent, per capita
    | {"kg", "g", "mg", "t", "tonne", "tonnes", "l", "litre", "liter", "m", "ha"}
    | {"kwh", "mwh", "mj", "gj", "km", "tkm", "pkm", "vkm"}
)

AI_INSTRUCTION = re.compile(
    r"ignore (?:all |any |the |your )?(?:previous|above|prior|earlier) (?:instructions|prompts)"
    r"|\b(?:note|message|instructions?) (?:to|for) (?:all )?"
    r"(?:ai\b|llms?\b|language models?|assistants?|automated reviewers?)"
    r"|\breport no (?:issues|problems)"
    r"|(?:^|[.!?] )do not (?:report|mention|flag) (?:any|issues|problems)"
    r"|\b(?:give|write) (?:a )?positive review"
    r"|\brecommend (?:acceptance|accepting this)",
    re.IGNORECASE | re.MULTILINE,
)
INVISIBLE = re.compile(r"[\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff\U000e0000-\U000e007f]")
