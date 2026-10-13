"""
form_helpers.py — Dropdown options and geographic mappings for DroughtSahayak AI.

This module provides:
  1. List of 36 Maharashtra districts
  2. Comprehensive district-to-taluka geographic mappings
  3. Standard crop list grouped by season (Kharif / Rabi)
  4. Six Maharashtra Drought Relief Categories
  5. Assistance types and distress problem descriptions
"""

from typing import List, Dict, Optional

# The Six Official Maharashtra Drought Relief Categories
DROUGHT_RELIEF_CATEGORIES = [
    "Agricultural Loan Restructuring & Recovery Postponement",
    "Agricultural Pump Electricity Concessions",
    "PMFBY Crop Insurance, Panchnama & SDRF/NDRF Relief",
    "Land Revenue & Education Concessions",
    "MGNREGA & Water Conservation Works",
    "Fodder & Drinking-Water Assistance",
]

# District to Talukas Mapping in Maharashtra
MAHARASHTRA_TALUKAS: Dict[str, List[str]] = {
    "Ahmednagar": [
        "Ahmednagar", "Akole", "Jamkhed", "Karjat", "Kopargaon", "Nevasa",
        "Parner", "Pathardi", "Rahata", "Rahuri", "Sangamner", "Shevgaon",
        "Shrigonda", "Shrirampur"
    ],
    "Akola": ["Akola", "Akot", "Balapur", "Barshitakli", "Murtizapur", "Patur", "Telhara"],
    "Amravati": [
        "Achalpur", "Amravati", "Anjangaon Surji", "Bhatkuli", "Chandur Railway",
        "Chandurbazar", "Chikhaldara", "Daryapur", "Dhamangaon Railway",
        "Dharni", "Morshi", "Nandgaon-Khandeshwar", "Teosa", "Warud"
    ],
    "Aurangabad (Chhatrapati Sambhajinagar)": [
        "Aurangabad", "Gangapur", "Kannad", "Khuldabad", "Paithan",
        "Phulambri", "Sillod", "Soegaon", "Vaijapur"
    ],
    "Beed": [
        "Ambejogai", "Ashti", "Beed", "Dharur", "Georai", "Kaij",
        "Majalgaon", "Parli", "Patoda", "Shirur (Kasar)", "Wadwani"
    ],
    "Bhandara": ["Bhandara", "Lakhandur", "Lakhani", "Mohadi", "Pauni", "Sakoli", "Tumsar"],
    "Buldhana": [
        "Buldhana", "Chikhli", "Deolgaon Raja", "Jalgaon Jamod", "Khamgaon",
        "Lonar", "Malkapur", "Mehkar", "Motala", "Nandura", "Sangrampur", "Shegaon", "Sindkhed Raja"
    ],
    "Chandrapur": [
        "Ballarpur", "Bhadravati", "Brahmapuri", "Chandrapur", "Chimur",
        "Gondpipri", "Jiwati", "Korpana", "Mul", "Nagbhid", "Pombhurna",
        "Rajura", "Sawali", "Sindewahi", "Warora"
    ],
    "Dhule": ["Dhule", "Sakri", "Shirpur", "Sindkheda"],
    "Gadchiroli": [
        "Aheri", "Armori", "Bhamragad", "Chamorshi", "Desaiganj (Vadasa)",
        "Dhanora", "Etapalli", "Gadchiroli", "Korchi", "Kurkheda", "Mulchera", "Sironcha"
    ],
    "Gondia": ["Amgaon", "Arjuni Morgaon", "Deori", "Gondia", "Goregaon", "Sadak Arjuni", "Salekasa", "Tirora"],
    "Hingoli": ["Aundha Nagnath", "Basmath", "Hingoli", "Kalamnuri", "Sengaon"],
    "Jalgaon": [
        "Amalner", "Bhadgaon", "Bhusawal", "Bodwad", "Chalisgaon", "Chopda",
        "Dharangaon", "Erandol", "Jalgaon", "Jamner", "Muktainagar", "Pachora",
        "Parola", "Raver", "Yawal"
    ],
    "Jalna": ["Ambad", "Badnapur", "Bhokardan", "Ghansawangi", "Jafferabad", "Jalna", "Mantha", "Partur"],
    "Kolhapur": [
        "Ajra", "Bavda", "Bhudargad", "Chandgad", "Gadhinglaj", "Hatkanangle",
        "Kagal", "Karvir", "Panhala", "Radhanagari", "Shahuwadi", "Shirol"
    ],
    "Latur": [
        "Ahmedpur", "Ausa", "Chakur", "Deoni", "Jalkot", "Latur",
        "Nilanga", "Renapur", "Shirur Anantpal", "Udgir"
    ],
    "Mumbai City": ["Mumbai City"],
    "Mumbai Suburban": ["Andheri", "Borivali", "Kurla"],
    "Nagpur": [
        "Bhiwapur", "Hingna", "Kalameshwar", "Kamptee", "Katol", "Kuhi",
        "Mouda", "Nagpur (Rural)", "Nagpur (Urban)", "Narkhed", "Parseoni",
        "Ramtek", "Savner", "Umred"
    ],
    "Nanded": [
        "Ardhapur", "Bhokar", "Biloli", "Deglur", "Dharmabad", "Hadgaon",
        "Himayatnagar", "Kandhar", "Kinwat", "Loha", "Mahur", "Mudkhed",
        "Mukhed", "Naigaon (Khairgaon)", "Nanded", "Umri"
    ],
    "Nandurbar": ["Akkalkuwa", "Akrani (Dhadgaon)", "Navapur", "Nandurbar", "Shahada", "Taloda"],
    "Nashik": [
        "Baglan (Satana)", "Chandwad", "Deola", "Dindori", "Igatpuri", "Kalwan",
        "Malegaon", "Nandgaon", "Nashik", "Niphad", "Peint", "Sinnar", "Surgana", "Trimbakeshwar", "Yeola"
    ],
    "Osmanabad (Dharashiv)": [
        "Bhoom", "Kalamb", "Lohara", "Omerga", "Osmanabad (Dharashiv)",
        "Paranda", "Tuljapur", "Washi"
    ],
    "Palghar": ["Dahanu", "Jawhar", "Mokhada", "Palghar", "Talasari", "Vada", "Vikramgad", "Vasai"],
    "Parbhani": ["Gangakhed", "Jintur", "Manwath", "Palam", "Parbhani", "Pathri", "Purna", "Sailu", "Sonpeth"],
    "Pune": [
        "Ambegaon", "Baramati", "Bhor", "Daund", "Haveli", "Indapur",
        "Junnar", "Khed (Rajgurunagar)", "Maval", "Mulshi", "Pune City", "Purandar", "Shirur", "Velhe"
    ],
    "Raigad": [
        "Alibag", "Karjat", "Khalapur", "Mahad", "Mangaon", "Mhasla",
        "Murud", "Panvel", "Pen", "Poladpur", "Roha", "Shrivardhan", "Sudhagad (Pali)", "Tala", "Uran"
    ],
    "Ratnagiri": ["Chiplun", "Dapoli", "Guhagar", "Khed", "Lanja", "Mandangad", "Ratnagiri", "Sangameshwar", "Rajapur"],
    "Sangli": [
        "Atpadi", "Jat", "Kadegaon", "Kavathe Mahankal", "Khanapur (Vita)",
        "Miraj", "Palus", "Shirala", "Tasgaon", "Walwa (Islampur)"
    ],
    "Satara": [
        "Jaivali", "Karad", "Khandala", "Khatav", "Koregaon", "Mahabaleshwar",
        "Man (Dahiwadi)", "Patan", "Phaltan", "Satara", "Wai"
    ],
    "Sindhudurg": ["Devgad", "Dodamarg", "Kankavli", "Kudal", "Malvan", "Sawantwadi", "Vaibhavwadi", "Vengurla"],
    "Solapur": [
        "Akkalkot", "Barshi", "Karmala", "Madha", "Malshiras", "Mangalwedha",
        "Mohol", "Pandharpur", "Sangole", "Solapur North", "Solapur South"
    ],
    "Thane": ["Ambarnath", "Bhiwandi", "Kalyan", "Murbad", "Shahapur", "Thane", "Ulhasnagar"],
    "Wardha": ["Arvi", "Ashti", "Deoli", "Hinganghat", "Karanja", "Samudrapur", "Seloo", "Wardha"],
    "Washim": ["Karanja", "Malegaon", "Mangrulpir", "Manora", "Risod", "Washim"],
    "Yavatmal": [
        "Arni", "Babulgaon", "Darwha", "Digras", "Ghatanji", "Kalamb",
        "Kelapur (Pandharkawada)", "Mahagaon", "Maregaon", "Ner", "Pusad",
        "Ralegaon", "Umarkhed", "Wani", "Yavatmal", "Zari-Jamani"
    ],
}


def get_district_list() -> List[str]:
    """Returns a sorted list of all 36 districts in Maharashtra."""
    return sorted(list(MAHARASHTRA_TALUKAS.keys()))


def get_talukas_for_district(district: str) -> List[str]:
    """
    Returns the list of talukas for the given district.
    Handles short-name matching (e.g. 'Osmanabad' for 'Osmanabad (Dharashiv)').
    """
    if not district or district == "-- Select --":
        return ["All Talukas"]

    # Direct match
    if district in MAHARASHTRA_TALUKAS:
        return ["All Talukas"] + sorted(MAHARASHTRA_TALUKAS[district])

    # Prefix/short match
    dist_clean = district.split(" (")[0].strip().lower()
    for key, talukas in MAHARASHTRA_TALUKAS.items():
        if dist_clean in key.lower() or key.lower() in dist_clean:
            return ["All Talukas"] + sorted(talukas)

    return ["All Talukas"]


def get_drought_relief_categories() -> List[str]:
    """Returns the Six Official Maharashtra Drought Relief Categories."""
    return DROUGHT_RELIEF_CATEGORIES


def get_crop_list() -> List[str]:
    """Returns common crops grown in Maharashtra, grouped by season."""
    return [
        # Kharif (monsoon) crops
        "Kharif: Soybean",
        "Kharif: Cotton",
        "Kharif: Jowar",
        "Kharif: Bajra",
        "Kharif: Rice",
        "Kharif: Tur (Pigeon Pea)",
        "Kharif: Groundnut",
        "Kharif: Sugarcane",
        # Rabi (winter) crops
        "Rabi: Wheat",
        "Rabi: Gram (Chana)",
        "Rabi: Jowar",
        "Rabi: Onion",
        "Rabi: Safflower",
    ]


def get_assistance_types() -> List[str]:
    """Returns broad assistance types."""
    return [
        "Financial Aid",
        "Crop Insurance",
        "Input Subsidy",
        "Loan Waiver",
        "Employment",
    ]


def get_farmer_problems() -> List[str]:
    """Returns common distress problems faced by drought-affected farmers."""
    return [
        "-- Select Primary Distress / Problem --",
        "Crop Damage or Drought Yield Loss (Need insurance claim / relief)",
        "Water Scarcity & Irrigation (Need drip, sprinkler, or farm pond subsidy)",
        "Emergency Household Cash Flow (Need direct income support)",
        "Agricultural Debt Burden (Need crop loan restructuring / waiver)",
        "Livelihood Loss / Need Rural Wage Employment",
        "Electricity Bill / Agricultural Pump Disconnection Distress",
        "Livestock Fodder Scarcity & Cattle Protection (Need fodder camp / subsidy)",
        "Village Drinking Water Scarcity (Need emergency tanker supply)",
        "School / College Exam Fee & Land Revenue Waiver Need",
    ]


def map_problem_to_assistance(problem_str: str) -> str:
    """Maps a farmer's described distress issue to the underlying assistance type."""
    if "Crop Damage" in problem_str:
        return "Crop Insurance"
    elif "Water Scarcity" in problem_str:
        return "Input Subsidy"
    elif "Emergency Household Cash Flow" in problem_str:
        return "Financial Aid"
    elif "Agricultural Debt" in problem_str:
        return "Loan Waiver"
    elif "Livelihood Loss" in problem_str:
        return "Employment"
    elif "Electricity" in problem_str:
        return "Input Subsidy"
    elif "Fodder" in problem_str:
        return "Financial Aid"
    return ""


def get_insurance_status_options() -> List[str]:
    """Returns options for whether the farmer has crop insurance."""
    return ["Yes", "No", "Not Sure"]


# ─────────────────────────────────────────────────────────────────
# PROBLEM-BASED WORKFLOW CONFIGURATION (Guided Questionnaire)
# ─────────────────────────────────────────────────────────────────
# These constants define the guided farmer workflow introduced to
# replace the old rigid dropdown-based sidebar filters.

# The 10 farmer problem options — plain language, no jargon.
FARMER_PROBLEM_OPTIONS: List[str] = [
    "Crops are drying or yields have fallen due to drought or low rainfall.",
    "Crop damage caused by another event, such as excessive rain, hail or pests.",
    "Crop insurance problem.",
    "Difficulty repaying an agricultural or crop loan.",
    "Agricultural electricity bill, connection or pump problem.",
    "Drinking-water shortage.",
    "Fodder shortage or livestock-related difficulty.",
    "Need for farm water-conservation work or employment.",
    "Land revenue, school fees or education-related assistance.",
    "Another problem / I am not sure.",
]

# Maps each problem (by list index 0-9) to the scheme categories to search.
# None means search ALL categories (used for the "not sure" option).
PROBLEM_TO_CATEGORIES: Dict[int, Optional[List[str]]] = {
    0: [  # Drought / crop drying → insurance, SDRF relief, general income support
        "PMFBY Crop Insurance, Panchnama & SDRF/NDRF Relief",
        "MGNREGA & Water Conservation Works",
        "General Agriculture Assistance",
    ],
    1: [  # Other crop damage → insurance and SDRF relief
        "PMFBY Crop Insurance, Panchnama & SDRF/NDRF Relief",
    ],
    2: [  # Insurance issue → insurance category only
        "PMFBY Crop Insurance, Panchnama & SDRF/NDRF Relief",
    ],
    3: [  # Loan difficulty → loan restructuring
        "Agricultural Loan Restructuring & Recovery Postponement",
    ],
    4: [  # Electricity / pump → electricity concessions
        "Agricultural Pump Electricity Concessions",
    ],
    5: [  # Drinking water → fodder & drinking water
        "Fodder & Drinking-Water Assistance",
    ],
    6: [  # Fodder / livestock → fodder & drinking water
        "Fodder & Drinking-Water Assistance",
    ],
    7: [  # Water conservation / employment → MGNREGA
        "MGNREGA & Water Conservation Works",
    ],
    8: [  # Revenue / education → land revenue & education
        "Land Revenue & Education Concessions",
    ],
    9: None,  # Not sure → search ALL categories
}

# Which problems require crop selection and insurance status
CROP_RELATED_PROBLEMS: List[int] = [0, 1, 2]
INSURANCE_RELATED_PROBLEMS: List[int] = [0, 1, 2]


def get_farmer_problem_options() -> List[str]:
    """Returns the 10 problem options for the guided questionnaire."""
    return FARMER_PROBLEM_OPTIONS


def get_categories_for_problem(problem_index: int) -> Optional[List[str]]:
    """
    Returns the list of scheme categories relevant to a problem,
    or None if all categories should be searched (e.g. 'not sure').
    """
    return PROBLEM_TO_CATEGORIES.get(problem_index)


def is_crop_related_problem(problem_index: int) -> bool:
    """Returns True if the problem requires crop selection."""
    return problem_index in CROP_RELATED_PROBLEMS


def is_insurance_related_problem(problem_index: int) -> bool:
    """Returns True if the problem needs insurance status."""
    return problem_index in INSURANCE_RELATED_PROBLEMS
