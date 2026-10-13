"""
geo_and_scheme_i18n.py — Complete Marathi localization mappings for Maharashtra
districts, talukas, government schemes, eligibility conditions, and documents.
"""

from typing import Dict, Optional
try:
    import streamlit as st
except ImportError:
    st = None


# =====================================================================
# 1. MAHARASHTRA DISTRICTS (36 DISTRICTS)
# =====================================================================
MARATHI_DISTRICTS: Dict[str, str] = {
    "Ahmednagar": "अहिल्यानगर (अहमदनगर)",
    "Akola": "अकोला",
    "Amravati": "अमरावती",
    "Aurangabad (Chhatrapati Sambhajinagar)": "छत्रपती संभाजीनगर (औरंगाबाद)",
    "Beed": "बीड",
    "Bhandara": "भंडारा",
    "Buldhana": "बुलढाणा",
    "Chandrapur": "चंद्रपूर",
    "Dhule": "धुळे",
    "Gadchiroli": "गडचिरोली",
    "Gondia": "गोंदिया",
    "Hingoli": "हिंगोली",
    "Jalgaon": "जळगाव",
    "Jalna": "जालना",
    "Kolhapur": "कोल्हापूर",
    "Latur": "लातूर",
    "Mumbai City": "मुंबई शहर",
    "Mumbai Suburban": "मुंबई उपनगर",
    "Nagpur": "नागपूर",
    "Nanded": "नांदेड",
    "Nandurbar": "नंदुरबार",
    "Nashik": "नाशिक",
    "Osmanabad (Dharashiv)": "धाराशिव (उस्मानाबाद)",
    "Palghar": "पालघर",
    "Parbhani": "परभणी",
    "Pune": "पुणे",
    "Raigad": "रायगड",
    "Ratnagiri": "रत्नागिरी",
    "Sangli": "सांगली",
    "Satara": "सातारा",
    "Sindhudurg": "सिंधुदुर्ग",
    "Solapur": "सोलापूर",
    "Thane": "ठाणे",
    "Wardha": "वर्धा",
    "Washim": "वाशीम",
    "Yavatmal": "यवतमाळ",
}


# =====================================================================
# 2. MAHARASHTRA TALUKAS (ALL 354 TALUKAS ACROSS ALL 36 DISTRICTS)
# =====================================================================
MARATHI_TALUKAS: Dict[str, str] = {
    "All Talukas": "सर्व तालुके",
    # Ahmednagar
    "Ahmednagar": "अहमदनगर",
    "Akole": "अकोले",
    "Jamkhed": "जामखेड",
    "Karjat": "कर्जत",
    "Kopargaon": "कोपरगाव",
    "Nevasa": "नेवासा",
    "Parner": "पारनेर",
    "Pathardi": "पाथर्डी",
    "Rahata": "राहाता",
    "Rahuri": "राहुरी",
    "Sangamner": "संगमनेर",
    "Shevgaon": "शेवगाव",
    "Shrigonda": "श्रीगोंदा",
    "Shrirampur": "श्रीरामपूर",
    # Akola
    "Akola": "अकोला",
    "Akot": "अकोट",
    "Balapur": "बाळापूर",
    "Barshitakli": "बार्शीटाकळी",
    "Murtizapur": "मुर्तिजापूर",
    "Patur": "पातूर",
    "Telhara": "तेल्हारा",
    # Amravati
    "Achalpur": "अचलपूर",
    "Amravati": "अमरावती",
    "Anjangaon Surji": "अंजनगाव सुर्जी",
    "Bhatkuli": "भातकुली",
    "Chandur Railway": "चांदूर रेल्वे",
    "Chandurbazar": "चांदूर बाजार",
    "Chikhaldara": "चिखलदरा",
    "Daryapur": "दर्यापूर",
    "Dhamangaon Railway": "धामणगाव रेल्वे",
    "Dharni": "धारणी",
    "Morshi": "मोर्शी",
    "Nandgaon-Khandeshwar": "नांदगाव खंडेश्वर",
    "Teosa": "तिवसा",
    "Warud": "वरुड",
    # Aurangabad
    "Aurangabad": "औरंगाबाद (छत्रपती संभाजीनगर)",
    "Gangapur": "गंगापूर",
    "Kannad": "कन्नड",
    "Khuldabad": "खुलताबाद",
    "Paithan": "पैठण",
    "Phulambri": "फुलंब्री",
    "Sillod": "सिल्लोड",
    "Soegaon": "सोयगाव",
    "Vaijapur": "वैजापूर",
    # Beed
    "Ambejogai": "अंबाजोगाई",
    "Ashti": "आष्टी",
    "Beed": "बीड",
    "Dharur": "धारूर",
    "Georai": "गेवराई",
    "Kaij": "केज",
    "Majalgaon": "माजलगाव",
    "Parli": "परळी (वैजनाथ)",
    "Patoda": "पाटोदा",
    "Shirur (Kasar)": "शिरूर (कासार)",
    "Wadwani": "वडवणी",
    # Bhandara
    "Bhandara": "भंडारा",
    "Lakhandur": "लाखांदूर",
    "Lakhani": "लाखनी",
    "Mohadi": "मोहाडी",
    "Pauni": "पवनी",
    "Sakoli": "साकोली",
    "Tumsar": "तुमसर",
    # Buldhana
    "Buldhana": "बुलढाणा",
    "Chikhli": "चिखली",
    "Deolgaon Raja": "देऊळगाव राजा",
    "Jalgaon Jamod": "जळगाव जामोद",
    "Khamgaon": "खामगाव",
    "Lonar": "लोणार",
    "Malkapur": "मलकापूर",
    "Mehkar": "मेहकर",
    "Motala": "मोताळा",
    "Nandura": "नांदुरा",
    "Sangrampur": "संग्रामपूर",
    "Shegaon": "शेगाव",
    "Sindkhed Raja": "सिंदखेड राजा",
    # Chandrapur
    "Ballarpur": "बल्लारपूर",
    "Bhadravati": "भद्रावती",
    "Brahmapuri": "ब्रह्मपुरी",
    "Chandrapur": "चंद्रपूर",
    "Chimur": "चिमूर",
    "Gondpipri": "गोंडपिपरी",
    "Jiwati": "जिवती",
    "Korpana": "कोरपना",
    "Mul": "मूल",
    "Nagbhid": "नागभीड",
    "Pombhurna": "पोंभुर्णा",
    "Rajura": "राजुरा",
    "Sawali": "सावली",
    "Sindewahi": "सिंदेवाही",
    "Warora": "वरोरा",
    # Dhule
    "Dhule": "धुळे",
    "Sakri": "साक्री",
    "Shirpur": "शिरपूर",
    "Sindkheda": "शिंदखेडा",
    # Gadchiroli
    "Aheri": "अहेरी",
    "Armori": "आरमोरी",
    "Bhamragad": "भामरागड",
    "Chamorshi": "चामोर्शी",
    "Desaiganj (Vadasa)": "देसाईगंज (वडसा)",
    "Dhanora": "धानोरा",
    "Etapalli": "एटापल्ली",
    "Gadchiroli": "गडचिरोली",
    "Korchi": "कोरची",
    "Kurkheda": "कुरखेडा",
    "Mulchera": "मुलचेरा",
    "Sironcha": "सिरोंचा",
    # Gondia
    "Amgaon": "आमगाव",
    "Arjuni Morgaon": "अर्जुनी मोरगाव",
    "Deori": "देवरी",
    "Gondia": "गोंदिया",
    "Goregaon": "गोरेगाव",
    "Sadak Arjuni": "सडक अर्जुनी",
    "Salekasa": "सालेकसा",
    "Tirora": "तिरोडा",
    # Hingoli
    "Aundha Nagnath": "औंढा नागनाथ",
    "Basmath": "वसमत",
    "Hingoli": "हिंगोली",
    "Kalamnuri": "कळमनुरी",
    "Sengaon": "सेनगाव",
    # Jalgaon
    "Amalner": "अमळनेर",
    "Bhadgaon": "भडगाव",
    "Bhusawal": "भुसावळ",
    "Bodwad": "बोदवड",
    "Chalisgaon": "चाळीसगाव",
    "Chopda": "चोपडा",
    "Dharangaon": "धरणगाव",
    "Erandol": "एरंडोल",
    "Jalgaon": "जळगाव",
    "Jamner": "जामनेर",
    "Muktainagar": "मुक्ताईनगर",
    "Pachora": "पाचोरा",
    "Parola": "पारोळा",
    "Raver": "रावेर",
    "Yawal": "यावल",
    # Jalna
    "Ambad": "अंबड",
    "Badnapur": "बदनापूर",
    "Bhokardan": "भोकरदन",
    "Ghansawangi": "घनसावंगी",
    "Jafferabad": "जाफ्राबाद",
    "Jalna": "जालना",
    "Mantha": "मंठा",
    "Partur": "परतूर",
    # Kolhapur
    "Ajra": "आजरा",
    "Bavda": "बावडा",
    "Bhudargad": "भुदरगड",
    "Chandgad": "चंदगड",
    "Gadhinglaj": "गडहिंग्लज",
    "Hatkanangle": "हातकणंगले",
    "Kagal": "कागल",
    "Karvir": "करवीर",
    "Panhala": "पन्हाळा",
    "Radhanagari": "राधानगरी",
    "Shahuwadi": "शाहूवाडी",
    "Shirol": "शिरोळ",
    # Latur
    "Ahmedpur": "अहमदपूर",
    "Ausa": "औसा",
    "Chakur": "चाकूर",
    "Deoni": "देवणी",
    "Jalkot": "जळकोट",
    "Latur": "लातूर",
    "Nilanga": "निलंगा",
    "Renapur": "रेणापूर",
    "Shirur Anantpal": "शिरूर अनंतपाळ",
    "Udgir": "उदगीर",
    # Mumbai
    "Mumbai City": "मुंबई शहर",
    "Mumbai Suburban": "मुंबई उपनगर",
    "Andheri": "अंधेरी",
    "Borivali": "बोरिवली",
    "Kurla": "कुर्ला",
    # Nagpur
    "Bhiwapur": "भिवापूर",
    "Hingna": "हिंगणा",
    "Kalameshwar": "कळमेश्वर",
    "Kamptee": "कामठी",
    "Katol": "काटोल",
    "Kuhi": "कुही",
    "Mouda": "मौदा",
    "Nagpur (Rural)": "नागपूर (ग्रामीण)",
    "Nagpur (Urban)": "नागपूर (शहर)",
    "Narkhed": "नरखेड",
    "Parseoni": "पारशिवनी",
    "Ramtek": "रामटेक",
    "Savner": "सावनेर",
    "Umred": "उमरेड",
    # Nanded
    "Ardhapur": "अर्धापूर",
    "Bhokar": "भोकर",
    "Biloli": "बिलोली",
    "Deglur": "देगलूर",
    "Dharmabad": "धर्माबाद",
    "Hadgaon": "हदगाव",
    "Himayatnagar": "हिमायतनगर",
    "Kandhar": "कंधार",
    "Kinwat": "किनवट",
    "Loha": "लोहा",
    "Mahur": "माहूर",
    "Mudkhed": "मुदखेड",
    "Mukhed": "मुखेड",
    "Naigaon (Khairgaon)": "नायगाव (खैरगाव)",
    "Nanded": "नांदेड",
    "Umri": "उमरी",
    # Nandurbar
    "Akkalkuwa": "अक्कलकुवा",
    "Akrani (Dhadgaon)": "अक्राणी (धडगाव)",
    "Navapur": "नवापूर",
    "Nandurbar": "नंदुरबार",
    "Shahada": "शहादा",
    "Taloda": "तळोदा",
    # Nashik
    "Baglan (Satana)": "बागलाण (सटाणा)",
    "Chandwad": "चांदवड",
    "Deola": "देवळा",
    "Dindori": "दिंडोरी",
    "Igatpuri": "इगतपुरी",
    "Kalwan": "कळवण",
    "Malegaon": "मालेगाव",
    "Nandgaon": "नांदगाव",
    "Nashik": "नाशिक",
    "Niphad": "निफाड",
    "Peint": "पेठ",
    "Sinnar": "सिन्नर",
    "Surgana": "सुरगाणा",
    "Trimbakeshwar": "त्र्यंबकेश्वर",
    "Yeola": "येवला",
    # Osmanabad / Dharashiv
    "Bhoom": "भूम",
    "Kalamb": "कळंब",
    "Lohara": "लोहारा",
    "Omerga": "उमरगा",
    "Osmanabad (Dharashiv)": "धाराशिव (उस्मानाबाद)",
    "Paranda": "परांडा",
    "Tuljapur": "तुळजापूर",
    "Washi": "वाशी",
    # Palghar
    "Dahanu": "डहाणू",
    "Jawhar": "जव्हार",
    "Mokhada": "मोखाडा",
    "Palghar": "पालघर",
    "Talasari": "तलासरी",
    "Vada": "वाडा",
    "Vikramgad": "विक्रमगड",
    "Vasai": "वसई",
    # Parbhani
    "Gangakhed": "गंगाखेड",
    "Jintur": "जिंतूर",
    "Manwath": "मानवत",
    "Palam": "पालम",
    "Parbhani": "परभणी",
    "Pathri": "पाथरी",
    "Purna": "पूर्णा",
    "Sailu": "सेलू",
    "Sonpeth": "सोनपेठ",
    # Pune
    "Ambegaon": "आंबेगाव",
    "Baramati": "बारामती",
    "Bhor": "भोर",
    "Daund": "दौंड",
    "Haveli": "हवेली",
    "Indapur": "इंदापूर",
    "Junnar": "जुन्नर",
    "Khed (Rajgurunagar)": "खेड (राजगुरुनगर)",
    "Maval": "मावळ",
    "Mulshi": "मुळशी",
    "Pune City": "पुणे शहर",
    "Purandar": "पुरंदर",
    "Shirur": "शिरूर",
    "Velhe": "वेल्हे",
    # Raigad
    "Alibag": "अलिबाग",
    "Khalapur": "खालापूर",
    "Mahad": "महाड",
    "Mangaon": "माणगाव",
    "Mhasla": "म्हसळा",
    "Murud": "मुरुड",
    "Panvel": "पनवेल",
    "Pen": "पेण",
    "Poladpur": "पोलादपूर",
    "Roha": "रोहा",
    "Shrivardhan": "श्रीवर्धन",
    "Sudhagad (Pali)": "सुधागड (पाली)",
    "Tala": "तळा",
    "Uran": "उरण",
    # Ratnagiri
    "Chiplun": "चिपळूण",
    "Dapoli": "दापोली",
    "Guhagar": "गुहागर",
    "Khed": "खेड",
    "Lanja": "लांजा",
    "Mandangad": "मंडणगड",
    "Ratnagiri": "रत्नागिरी",
    "Sangameshwar": "संगमेश्वर",
    "Rajapur": "राजापूर",
    # Sangli
    "Atpadi": "आटपाडी",
    "Jat": "जत",
    "Kadegaon": "कडेगाव",
    "Kavathe Mahankal": "कवठे महांकाळ",
    "Khanapur (Vita)": "खानापूर (विटा)",
    "Miraj": "मिरज",
    "Palus": "पलूस",
    "Shirala": "शिराळा",
    "Tasgaon": "तासगाव",
    "Walwa (Islampur)": "वाळवा (इस्लामपूर)",
    # Satara
    "Jaivali": "जावळी",
    "Karad": "कराड",
    "Khandala": "खंडाळा",
    "Khatav": "खटाव",
    "Koregaon": "कोरेगाव",
    "Mahabaleshwar": "महाबळेश्वर",
    "Man (Dahiwadi)": "माण (दहीवडी)",
    "Patan": "पाटण",
    "Phaltan": "फलटण",
    "Satara": "सातारा",
    "Wai": "वाई",
    # Sindhudurg
    "Devgad": "देवगड",
    "Dodamarg": "दोडामार्ग",
    "Kankavli": "कणकवली",
    "Kudal": "कुडाळ",
    "Malvan": "मालवण",
    "Sawantwadi": "सावंतवाडी",
    "Vaibhavwadi": "वैभववाडी",
    "Vengurla": "वेंगुर्ला",
    # Solapur
    "Akkalkot": "अक्कलकोट",
    "Barshi": "बार्शी",
    "Karmala": "करमाळा",
    "Madha": "माढा",
    "Malshiras": "माळशिरस",
    "Mangalwedha": "मंगळवेढा",
    "Mohol": "मोहोळ",
    "Pandharpur": "पंढरपूर",
    "Sangole": "सांगोला",
    "Solapur North": "उत्तर सोलापूर",
    "Solapur South": "दक्षिण सोलापूर",
    # Thane
    "Ambarnath": "अंबरनाथ",
    "Bhiwandi": "भिवंडी",
    "Kalyan": "कल्याण",
    "Murbad": "मुरबाड",
    "Shahapur": "शहापूर",
    "Thane": "ठाणे",
    "Ulhasnagar": "उल्हासनगर",
    # Wardha
    "Arvi": "आर्वी",
    "Deoli": "देवळी",
    "Hinganghat": "हिंगणघाट",
    "Karanja": "कारंजा",
    "Samudrapur": "समुद्रपूर",
    "Seloo": "सेलू",
    "Wardha": "वर्धा",
    # Washim
    "Mangrulpir": "मंगरूळपीर",
    "Manora": "मानोरा",
    "Risod": "रिसोड",
    "Washim": "वाशीम",
    # Yavatmal
    "Arni": "आर्णी",
    "Babulgaon": "बाभुळगाव",
    "Darwha": "दारव्हा",
    "Digras": "दिग्रस",
    "Ghatanji": "घाटंजी",
    "Kelapur (Pandharkawada)": "केळापूर (पांढरकवडा)",
    "Mahagaon": "महागाव",
    "Maregaon": "मारेगाव",
    "Ner": "नेर",
    "Pusad": "पुसद",
    "Ralegaon": "राळेगाव",
    "Umarkhed": "उमरखेड",
    "Wani": "वणी",
    "Yavatmal": "यवतमाळ",
    "Zari-Jamani": "झरी जामणी",
}


# =====================================================================
# 3. SCHEME NAMES & PURPOSES LOCALIZATION
# =====================================================================
MARATHI_SCHEME_NAMES: Dict[str, str] = {
    "Pradhan Mantri Fasal Bima Yojana (PMFBY)": "प्रधानमंत्री पीक विमा योजना (PMFBY)",
    "Maharashtra State Drought Input Subsidy (NDRF/SDRF)": "महाराष्ट्र राज्य दुष्काळ इनपुट सबसिडी / मदत निधी (SDRF/NDRF)",
    "Maharashtra State Drought Crop Loan Restructuring & Recovery Moratorium": "महाराष्ट्र राज्य दुष्काळी पीक कर्ज पुनर्गठन व कर्ज वसुली स्थगिती",
    "Mukhyamantri Baliraja Vij Savlat Yojana & Drought Disconnection Stay": "मुख्यमंत्री बळीराजा वीज सवलत योजना व वीज जोडणी संरक्षण",
    "Drought-Declared Talukas Land Revenue (Shetshara) Suspension & Exam Fee Waiver": "दुष्काळग्रस्त तालुके शेतसारा तहकुबी व परीक्षा फी माफी",
    "MGNREGA 150-Day Drought Employment Guarantee & Farm Water Works": "मनरेगा १५० दिवस दुष्काळ रोजगार हमी व शेती जलसंधारण कामे",
    "Emergency Drinking Water Supply by Government Tankers (Scarcity Talukas)": "टंचाईग्रस्त गावांमध्ये शासकीय टँकरद्वारे आपत्कालीन पिण्याचे पाणीपुरवठा",
    "Government Cattle Fodder Camps (Chara Chhavani) & Fodder Subsidy": "शासकीय चारा छावण्या व पशुखाद्य अनुदान योजना",
    "Nanaji Deshmukh Krishi Sanjivani Yojana (PoCRA)": "नानाजी देशमुख कृषी संजीवनी प्रकल्प (पोकरा - PoCRA)",
    "PM-KISAN Samman Nidhi": "प्रधानमंत्री किसान सन्मान निधी (PM-KISAN)",
    "Namo Shetkari Mahasanman Nidhi Yojana": "नमो शेतकरी महासन्मान निधी योजना",
    "Maharashtra Historical Farm Loan Waiver (Special Drought Window Prototype)": "महाराष्ट्र ऐतिहासिक शेतकरी कर्जमाफी योजना (दुष्काळ साहाय्य प्रारूप)",
}

MARATHI_SCHEME_PURPOSES: Dict[str, str] = {
    "Pradhan Mantri Fasal Bima Yojana (PMFBY)": "दुष्काळ, पावसाचा खंड किंवा अवकाळी पावसामुळे पिकांचे नुकसान झाल्यास शेतकऱ्यांना सर्वसमावेशक पीक विमा संरक्षण व भरपाई देणे.",
    "Maharashtra State Drought Input Subsidy (NDRF/SDRF)": "दुष्काळ किंवा तीव्र पर्जन्यतुटीमुळे ३३% पेक्षा जास्त पीक नुकसान झालेल्या शेतकऱ्यांना महसूल व आपत्ती व्यवस्थापन विभागामार्फत थेट आर्थिक मदत व इनपुट अनुदान देणे.",
    "Maharashtra State Drought Crop Loan Restructuring & Recovery Moratorium": "दुष्काळग्रस्त शेतकऱ्यांच्या चालू अल्पमुदत पीक कर्जाचे मध्यम मुदत कर्जात रूपांतर करून एक वर्षाची वसुली स्थगिती (Moratorium) देणे.",
    "Mukhyamantri Baliraja Vij Savlat Yojana & Drought Disconnection Stay": "महावितरणच्या कृषी वीजग्राहकांना वीज बिलात सवलत देणे आणि दुष्काळग्रस्त भागात वीज जोडणी खंडित करण्यास स्थगिती देणे.",
    "Drought-Declared Talukas Land Revenue (Shetshara) Suspension & Exam Fee Waiver": "दुष्काळग्रस्त तालुक्यातील शेतजमिनीचा शेतसारा स्थगित करणे आणि शेतकऱ्यांच्या मुलांचे शालेय व महाविद्यालयीन परीक्षा शुल्क माफ करणे.",
    "MGNREGA 150-Day Drought Employment Guarantee & Farm Water Works": "दुष्काळग्रस्त भागातील ग्रामीण कुटुंबांना दरवर्षी १०० ऐवजी १५० दिवसांचा हक्काचा अकुशल रोजगार आणि शेतात जलसंधारणाची कामे उपलब्ध करून देणे.",
    "Emergency Drinking Water Supply by Government Tankers (Scarcity Talukas)": "भूजल पातळी खालावल्याने तीव्र पाणीटंचाई निर्माण झालेल्या गावे व वाड्यांमध्ये शासकीय टँकरद्वारे मोफत पिण्याचे पाणी पुरवणे.",
    "Government Cattle Fodder Camps (Chara Chhavani) & Fodder Subsidy": "दुष्काळात पशुधनाच्या संरक्षणासाठी शासकीय चारा छावण्या उभारणे आणि मोफत चारा, पाणी व आरोग्य सेवा पुरवणे.",
    "Nanaji Deshmukh Krishi Sanjivani Yojana (PoCRA)": "हवामान बदलास अनुकूल शेतीसाठी शेततळे, ठिबक/तुषार सिंचन, शेडनेट आणि फलोत्पादनासाठी थेट डीबीटी अनुदान देणे.",
    "PM-KISAN Samman Nidhi": "पात्र शेतकरी कुटुंबांना केंद्र सरकारकडून दरवर्षी ₹६,००० (₹२,००० चे ३ हप्ते) थेट बँक खात्यात जमा करणे.",
    "Namo Shetkari Mahasanman Nidhi Yojana": "पीएम-किसान योजनेच्या धर्तीवर महाराष्ट्र शासनाकडून अतिरिक्त ₹६,००० (वार्षिक एकूण ₹१२,०००) थेट बँक खात्यात जमा करणे.",
    "Maharashtra Historical Farm Loan Waiver (Special Drought Window Prototype)": "गंभीर नैसर्गिक आपत्ती व दुष्काळात अडकलेल्या पात्र थकबाकीदार शेतकऱ्यांना कर्जमुक्ती देणे.",
}


# =====================================================================
# 4. ELIGIBILITY CONDITION CATEGORIES & TEXTS
# =====================================================================
MARATHI_CONDITION_CATEGORIES: Dict[str, str] = {
    "Farmer Type": "शेतकरी प्रवर्ग",
    "Enrolment Modality": "नोंदणी पद्धती",
    "Seasonal Cut-Off": "हंगामी अंतिम मुदत",
    "Farmer Premium Share": "शेतकरी विमा हप्ता हिस्सा",
    "72-Hour Intimation": "७२ तासांत पूर्वसूचना",
    "Drought Notification": "दुष्काळ अधिसूचना",
    "Damage Threshold": "नुकसान मर्यादा (३३%+)",
    "Landholding Limit": "जमीन मर्यादा (कमाल २ हेक्टर)",
    "Drought Declaration": "दुष्काळ जाहीर क्षेत्र",
    "Loan Status": "कर्ज स्थिती",
    "Bank Restructuring Application": "बँक पुनर्गठन अर्ज",
    "Consumer Type": "ग्राहक प्रकार",
    "Pump Capacity": "पंप क्षमता (७.५ एचपी पर्यंत)",
    "Disconnection Moratorium": "वीज जोडणी संरक्षण",
    "Geographic Eligibility": "भौगोलिक पात्रता",
    "Student Category": "विद्यार्थी प्रवर्ग",
    "Land Revenue Stay": "शेतसारा तहकुबी",
    "Household Eligibility": "कुटुंब पात्रता",
    "Job Card": "मनरेगा जॉब कार्ड",
    "150-Day Drought Window": "१५० दिवस दुष्काळ रोजगार",
    "Village Scarcity Criterion": "टंचाईग्रस्त गाव निकष",
    "Gram Panchayat Resolution": "ग्रामपंचायत ठराव",
    "Tehsildar / Sub-Divisional Officer Sanction": "तहसीलदार / उपविभागीय अधिकारी मंजुरी",
    "Livestock Ownership": "पशुधन मालकी",
    "Ear-Tagging & Health Registration": "पशु कान-टॅग (INAPH) नोंदणी",
    "Capped Cattle Entry": "कमाल जनावरे मर्यादा",
    "Geographic Scope": "प्रकल्प गावे व्याप्ती",
    "Farmer Priority": "शेतकरी प्राधान्य (अल्प/अत्यल्प)",
    "Online DBT Registration": "ऑनलाइन डीबीटी नोंदणी",
    "Land Ownership": "जमीन मालकी (७/१२)",
    "e-KYC Requirement": "ई-केवायसी (e-KYC)",
    "Statutory Exclusions": "शासकीय वगळलेले निकष",
    "PM-KISAN Linkage": "पीएम-किसान लाभार्थी संलग्नता",
    "Aadhaar DBT Seeding": "आधार डीबीटी बँक संलग्नता",
    "Land Verification": "जमीन महसूल पडताळणी",
    "Historical Cut-Off": "ऐतिहासिक मुदत निकष",
    "Exclusion Criteria": "अपवर्जन निकष",
}

MARATHI_CONDITION_TEXTS: Dict[str, str] = {
    "All farmers including sharecroppers and tenant farmers growing notified crops in notified areas are eligible.":
        "अधिसूचित क्षेत्रात अधिसूचित पिके घेणारे सर्व शेतकरी, कुळ शेतकरी आणि भाडेतत्त्वावरील शेतकरी पात्र आहेत.",
    "Loanee farmers with active Kisan Credit Card / crop loans are enrolled via bank; non-loanee farmers may enrol via CSC or National Crop Insurance Portal.":
        "किसान क्रेडिट कार्ड (KCC) किंवा पीक कर्ज असलेले शेतकरी बँकेमार्फत; बिगर-कर्जदार शेतकरी सीएससी किंवा विमा पोर्टलवरून नोंदणी करू शकतात.",
    "Enrolment and premium payment must be completed before the notified seasonal cut-off date.":
        "विमा नोंदणी आणि हप्ता भरणा अधिसूचित हंगामाच्या अंतिम मुदतीपूर्वी पूर्ण असणे अनिवार्य आहे.",
    "Capped premium contribution: Kharif food/oilseeds 2.0%, Rabi food/oilseeds 1.5%, Annual commercial/horticultural crops 5.0%. (In Maharashtra, state subsidy covers portion of farmer share as per current GR).":
        "शेतकऱ्यांचा विमा हप्ता हिस्सा मर्यादित: खरीप अन्नधान्य/गळित धान्य २.०%, रब्बी १.५%, वार्षिक नगदी/फळपिके ५.०% (महाराष्ट्रात १ रुपयात पीक विमा योजनेअंतर्गत राज्य शासन मोठा हिस्सा भरते).",
    "Localized calamities and post-harvest losses require mandatory intimation within 72 hours via Crop Insurance App or toll-free helpline.":
        "स्थानिक नैसर्गिक आपत्ती किंवा काढणीनंतरच्या नुकसानीची माहिती ७२ तासांच्या आत 'Crop Insurance App' किंवा टोल-फ्री क्रमांकावर देणे अनिवार्य आहे.",
    "Farm land must fall within a revenue taluka or circle officially declared as drought-affected in the state Government Resolution (GR).":
        "शेतजमीन राज्य शासनाने शासन निर्णयाद्वारे (GR) अधिकृतपणे दुष्काळ जाहीर केलेल्या महसूल तालुका किंवा मंडळात असणे आवश्यक आहे.",
    "Crop loss must exceed 33% as verified by the joint field survey (Panchnama) conducted by Revenue, Agriculture, and Zilla Parishad officials.":
        "महसूल, कृषी विभाग व जिल्हा परिषद अधिकाऱ्यांच्या संयुक्त पंचनाम्यानुसार पिकांचे किमान ३३% किंवा त्याहून अधिक नुकसान झालेले असावे.",
    "Assistance is disbursed up to a maximum ceiling of 2 hectares per farmer as per State Disaster Response Fund (SDRF) norms.":
        "राज्य आपत्ती प्रतिसाद निधी (SDRF) निकषांनुसार प्रति शेतकरी कमाल २ हेक्टर मर्यादेपर्यंत मदत थेट बँक खात्यात दिली जाते.",
    "Farmer must reside in an officially gazetted drought-affected taluka or circle.":
        "शेतकरी अधिकृतपणे दुष्काळ घोषित केलेल्या तालुक्यात किंवा महसूल मंडळात वास्तव्यास असावा.",
    "Short-term crop loan (KCC / Kharif/Rabi) disbursed by commercial, regional rural (RRB), or district central cooperative (DCCB) banks.":
        "व्यापारी बँका, ग्रामीण बँका (RRB) किंवा जिल्हा मध्यवर्ती सहकारी बँकांकडून (DCCB) घेतलेले चालू अल्पमुदत पीक कर्ज (KCC).",
    "Farmer must submit restructuring consent to their lending bank branch within the notified timeline.":
        "शेतकऱ्याने संबंधित बँक शाखेत विहित मुदतीत कर्ज पुनर्गठन संमती अर्ज सादर करणे आवश्यक आहे.",
    "Must be an active agricultural pump consumer (LT Agricultural) registered with MSEDCL / Mahavitaran.":
        "महावितरणकडे (MSEDCL) नोंदणीकृत सक्रिय कृषी पंप (LT शेतीपंप) वीज ग्राहक असणे आवश्यक आहे.",
    "Applicable for agricultural pump connections (up to 7.5 HP or as notified in the current GR).":
        "शेतीपंप वीज जोडणीसाठी लागू (७.५ अश्वशक्तीपर्यंत किंवा चालू शासन निर्णयानुसार अधिसूचित क्षमतेनुसार).",
    "In officially drought-declared circles, power utilities are instructed to refrain from disconnecting farm pumps during the drought season.":
        "अधिकृत दुष्काळ जाहीर मंडळांमध्ये दुष्काळ हंगामात शेतीपंपांची वीज जोडणी न तोडण्याचे शासनाचे स्पष्ट निर्देश आहेत.",
    "Farmer and student must be residents of talukas officially notified as drought-affected.":
        "शेतकरी आणि विद्यार्थी अधिकृत दुष्काळ घोषित तालुक्यातील रहिवासी असणे आवश्यक आहे.",
    "Waiver of state board, university, and technical exam fees for wards of cultivators in affected areas.":
        "दुष्काळी भागातील शेतकऱ्यांच्या पाल्यांचे राज्य मंडळ, विद्यापीठ व तंत्रशिक्षण परीक्षा शुल्क पूर्णपणे माफ केले जाते.",
    "Talathi and Tehsil offices stay recovery of annual land cess and village revenue during the declared drought period.":
        "दुष्काळ कालावधीत तलाठी व तहसील कार्यालयामार्फत वार्षिक जमीन महसूल (शेतसारा) वसुली तात्पुरती तहकूब केली जाते.",
    "Any adult member of a rural household willing to do unskilled manual labour in a drought-declared area.":
        "दुष्काळग्रस्त भागातील ग्रामीण कुटुंबातील कोणताही सज्ञान सदस्य जो अकुशल शारीरिक काम करण्यास तयार आहे.",
    "Must hold an active MGNREGA / EGS job card issued by the Gram Panchayat.":
        "ग्रामपंचायतीने दिलेले सक्रिय मनरेगा / रोहयो जॉब कार्ड असणे आवश्यक आहे.",
    "Permits up to 50 additional days of employment per household over the standard 100-day cap upon central/state notification.":
        "दुष्काळ अधिसूचनेनुसार प्रति कुटुंब नियमित १०० दिवसांऐवजी कमाल १५० दिवसांचा हक्काचा रोजगार मिळतो.",
    "Village / wadi where existing public borewells, wells, or piped water schemes have run dry.":
        "ज्या गाव किंवा वाडीतील सार्वजनिक विहिरी, बोअरवेल किंवा नळ पाणीपुरवठा योजना कोरडी पडली आहे.",
    "Gram Panchayat must pass a formal resolution requesting tanker water supply, verified by the Block Development Officer (BDO).":
        "ग्रामपंचायतीने टँकर मागणीचा अधिकृत ठराव मंजूर करून गट विकास अधिकारी (BDO) यांच्यामार्फत सादर करणे आवश्यक आहे.",
    "Sanctioned by Sub-Divisional Magistrate / District Collector based on groundwater survey.":
        "भूजल सर्वेक्षण यंत्रणेच्या (GSDA) अहवालानुसार उपविभागीय अधिकारी किंवा जिल्हाधिकाऱ्यांमार्फत टँकर मंजूर केला जातो.",
    "Farmer must own registered large cattle (cows, buffaloes, bullocks) or small ruminants in drought-notified taluka.":
        "दुष्काळग्रस्त तालुक्यातील शेतकऱ्याकडे स्वतःच्या मालकीची मोठी जनावरे (गाय, म्हैस, बैल) किंवा शेळ्या-मेंढ्या असणे आवश्यक आहे.",
    "Cattle must have Bharat Pashudhan (INAPH) 12-digit ear tags for admission into government fodder camps.":
        "शासकीय चारा छावणीत प्रवेशासाठी जनावरांच्या कानात १२-अंकी भारत पशुधन (INAPH) टॅग असणे अनिवार्य आहे.",
    "Maximum cattle ceiling per farming family as gazetted in the respective district collector circular.":
        "जिल्हाधिकारी परिपत्रकानुसार प्रति शेतकरी कुटुंब निश्चित केलेल्या कमाल मर्यादेपर्यंत जनावरांना छावणीत प्रवेश दिला जातो.",
    "Farm land must be situated in one of the project-notified climate-vulnerable villages across 15 designated districts in Marathwada, Vidarbha, and Jalgaon.":
        "शेतजमीन मराठवाडा, विदर्भ व जळगाव या १५ जिल्ह्यांतील प्रकल्प अधिसूचित ५,१४२ हवामान संवेदनशील गावांमध्ये असणे आवश्यक आहे.",
    "Priority accorded to small and marginal farmers (holding up to 2 hectares / 5 acres of land).":
        "अल्प व अत्यल्प भूधारक शेतकऱ्यांना (२ हेक्टर / ५ एकर पर्यंत जमीन असलेल्या) प्रथम प्राधान्य दिले जाते.",
    "Individual activities (farm ponds, shade nets, drip/sprinkler) require registration on DBT-PoCRA portal; Farmer Producer Companies/SHGs require collective verification.":
        "शेततळे, शेडनेट, ठिबक/तुषार सिंचन या घटकांसाठी DBT-PoCRA पोर्टलवर ऑनलाइन नोंदणी करणे आवश्यक आहे.",
    "Farmer family must hold cultivable land registered in their name in the state revenue records.":
        "शेतकरी कुटुंबाच्या नावावर राज्य भूमी अभिलेखात (७/१२) नोंद असलेली स्वतःची वहिवाटीयोग्य शेतजमीन असावी.",
    "Mandatory completion of biometric or OTP-based Aadhaar e-KYC on the PM-KISAN portal.":
        "पीएम-किसान पोर्टलवर बायोमेट्रिक किंवा ओटीपी आधारित आधार ई-केवायसी पूर्ण असणे अनिवार्य आहे.",
    "Institutional landholders, current/former constitutional post holders, serving/retired government employees (excluding Multi-Tasking Staff/Class IV), and income tax payers in the last assessment year are strictly excluded.":
        "संस्थात्मक जमीनधारक, घटनात्मक पदधारक, शासकीय कर्मचारी (वर्ग ४ वगळून) आणि आयकर भरणारे शेतकरी या योजनेतून वगळलेले आहेत.",
    "Farmer must be an approved, active beneficiary of the PM-KISAN scheme in Maharashtra.":
        "शेतकरी महाराष्ट्रातील केंद्र सरकारच्या पीएम-किसान योजनेचा मंजूर व सक्रिय लाभार्थी असणे आवश्यक आहे.",
    "Bank account must be seeded and verified on Mahadbt / PFMS portal.":
        "बँक खाते आधारशी संलग्न (Aadhaar Seeded) व महाडीबीटी/PFMS पोर्टलवर पडताळणीकृत असणे आवश्यक आहे.",
    "Land details must be verified against computerized Mahabhulekh land records.":
        "जमिनीची माहिती संगणकीकृत महाभूलेख (डिजिटल ७/१२) नोंदींशी जुळलेली असावी.",
    "Crop loan overdue within the historical cut-off date specified in previous debt waiver resolutions.":
        "मागील कर्जमाफी शासन निर्णयात नमूद केलेल्या कट-ऑफ तारखेपूर्वीचे थकीत पीक कर्ज असणे आवश्यक आहे.",
    "Institutional borrowers, elected representatives, and income-tax paying agriculturists are not eligible.":
        "संस्थात्मक कर्जदार, लोकप्रतिनिधी आणि आयकर भरणारे शेतकरी यासाठी पात्र नाहीत.",
}


# =====================================================================
# 5. DOCUMENTS LOCALIZATION
# =====================================================================
MARATHI_DOCUMENTS: Dict[str, str] = {
    "Land Records (7/12 Extract & 8-A)": "जमीन महसूल नोंद (७/१२ उतारा व ८-अ खाते उतारा)",
    "7/12 Extract": "७/१२ जमीन महसूल उतारा",
    "7/12 Extract of Parents / Cultivator": "पालक / खातेदाराचा ७/१२ उतारा",
    "7/12 Land Record Extract": "७/१२ शेतजमीन महसूल उतारा",
    "7/12 and 8-A Land Extract": "७/१२ आणि ८-अ खाते उतारा",
    "Digital 7/12 and 8-A Extract": "डिजिटल स्वाक्षरीत ७/१२ व ८-अ उतारा",
    "Land Record (7/12 Extract / Khatauni)": "जमीन अभिलेख (७/१२ उतारा / खतावणी)",
    "Aadhaar Card": "आधार कार्ड (Aadhaar Card)",
    "Aadhaar Card & Consent Form": "आधार कार्ड व संमती पत्र",
    "Aadhaar-Linked Bank / Post Office Account": "आधार संलग्न बँक / पोस्ट खाते",
    "Aadhaar-Linked Bank Account Passbook": "आधार संलग्न बँक पासबुक",
    "Aadhaar-Seeded Bank Account": "आधार-सीडेड बँक खाते तपशील",
    "Bank Passbook / Cancelled Cheque": "बँक पासबुक / रद्द केलेला धनादेश (Cancelled Cheque)",
    "Bank Passbook": "बँक पासबुक प्रत",
    "Bank Loan Passbook / Overdue Statement": "पीक कर्ज पासबुक / थकबाकी स्टेटमेंट",
    "Kisan Credit Card (KCC) / Loan Account Statement": "किसान क्रेडिट कार्ड (KCC) / पीक कर्ज खाते उतारा",
    "Crop Sowing Certificate / Self-Declaration": "पीक पेरा प्रमाणपत्र / स्वयंघोषणा पत्र (ई-पीक पाहणी)",
    "Tenancy Agreement / Consent Letter": "भाडेकरार / जमीन मालकाचे संमतीपत्र (कुळ शेतकऱ्यांसाठी)",
    "Joint Panchnama Loss Assessment Copy": "संयुक्त पंचनामा पीक नुकसान प्रत",
    "Drought Declaration Certificate / Talathi Panchnama": "दुष्काळ दाखला / तलाठी पंचनामा अहवाल",
    "Drought Area Resident / Talathi Certificate": "दुष्काळग्रस्त भागातील रहिवासी / तलाठी प्रमाणपत्र",
    "MSEDCL Agricultural Electricity Consumer Bill": "महावितरण कृषी वीज ग्राहक बिल (Consumer Bill)",
    "Electricity Bill / Water Source Proof": "वीज बिल / शेती पाणी स्त्रोत पुरावा",
    "Student College / School ID & Bonafide Certificate": "विद्यार्थी ओळखपत्र व बोनाफाईड प्रमाणपत्र (शाळा/कॉलेज)",
    "MGNREGA Job Card": "मनरेगा / रोहयो जॉब कार्ड (Job Card)",
    "Gram Panchayat Resolution for Water Scarcity": "ग्रामपंचायतीचा पाणीटंचाई व टँकर मागणी ठराव",
    "Groundwater Survey / GSDA Report": "भूजल सर्वेक्षण यंत्रणा (GSDA) पाणीटंचाई अहवाल",
    "Bharat Pashudhan Cattle Ear-Tag Registration Card": "भारत पशुधन (INAPH) जनावरांचे १२-अंकी कान-टॅग कार्ड",
    "PM-KISAN Registration / Beneficiary ID": "पीएम-किसान नोंदणी / लाभार्थी क्रमांक (Beneficiary ID)",
    "Caste Certificate": "सक्षम प्राधिकाऱ्याचे जात प्रमाणपत्र (लागू असल्यास)",
}

MARATHI_DOCUMENT_DESCRIPTIONS: Dict[str, str] = {
    "Valid land record extract showing survey number and ownership or registered tenant status.":
        "सर्व्हे नंबर, मालकी हक्क किंवा नोंदणीकृत कुळ दर्शवणारा अधिकृत ७/१२ व ८-अ उतारा.",
    "Mandatory biometric identity proof linked to bank account.":
        "बँक खात्याशी संलग्न असलेले अनिवार्य आधार ओळखपत्र.",
    "Active bank account details linked to Aadhaar (NPCI mapped) for Direct Benefit Transfer (DBT).":
        "थेट लाभ हस्तांतरणासाठी (DBT) आधार आणि एनपीसीआय (NPCI) जोडलेले सक्रिय बँक खाते.",
    "Sowing declaration or certificate issued by Talathi / Gram Sevak confirming the crop sown.":
        "ई-पीक पाहणी नोंद किंवा तलाठी / ग्रामसेवक यांनी दिलेले पीक पेरा प्रमाणपत्र.",
    "Registered agreement or landowner consent letter (required only for tenant/sharecropper farmers).":
        "नोंदणीकृत भाडेकरार किंवा जमीन मालकाचे संमतीपत्र (केवळ कुळ शेतकऱ्यांसाठी).",
    "Official joint survey report signed by Talathi, Agriculture Assistant, and Gram Sevak certifying damage >33%.":
        "३३% पेक्षा जास्त नुकसानीची खात्री देणारा तलाठी, कृषी सहाय्यक व ग्रामसेवक स्वाक्षरीत संयुक्त पंचनामा अहवाल.",
    "Account statement or passbook showing current short-term crop loan details eligible for conversion.":
        "मध्यम मुदत कर्जात रूपांतरास पात्र असलेल्या चालू पीक कर्जाचा बँक खाते उतारा.",
    "Application form consenting to loan restructuring and revised repayment schedule.":
        "कर्ज पुनर्गठन आणि सुधारित परतफेड वेळापत्रकास संमती देणारा विहित नमुन्यातील अर्ज.",
    "Recent electricity bill showing active agricultural consumer number (LT Agricultural connection).":
        "सक्रिय कृषी वीज ग्राहक क्रमांक (LT शेतीपंप जोडणी) दर्शवणारे अलीकडील वीज बिल.",
    "Valid student identity card and bonafide certificate issued by accredited school, college, or university.":
        "मान्यताप्राप्त शाळा, महाविद्यालय किंवा विद्यापीठाने दिलेले वैध ओळखपत्र व बोनाफाईड प्रमाणपत्र.",
    "Proof of active registration with Gram Panchayat under MGNREGA with applicant's photo and household details.":
        "अर्जदाराचा फोटो व कुटुंबाचा तपशील असलेले ग्रामपंचायतीचे सक्रिय मनरेगा जॉब कार्ड.",
    "Copy of Gram Panchayat resolution passed in Gram Sabha requesting emergency drinking water tanker supply.":
        "आपत्कालीन पिण्याच्या पाण्यासाठी ग्रामसभेत मंजूर केलेल्या ग्रामपंचायत ठरावाची प्रत.",
    "Official ear-tagging record under Bharat Pashudhan (INAPH) system with 12-digit RFID/visual tag numbers.":
        "भारत पशुधन (INAPH) प्रणालीअंतर्गत १२-अंकी RFID/टॅग क्रमांक असलेले अधिकृत पशु नोंदणी कार्ड.",
    "Active registration on Mahadbt / PoCRA portal for designated component subsidy.":
        "विहित घटकाच्या अनुदानासाठी महाडीबीटी किंवा पोकरा पोर्टलवरील सक्रिय नोंदणी पावती.",
}


# =====================================================================
# 6. LOCALIZATION GETTER HELPER FUNCTIONS
# =====================================================================
def _is_mr(lang: Optional[str] = None) -> bool:
    if lang is not None:
        return lang == "mr"
    if st is not None and hasattr(st, "session_state"):
        return st.session_state.get("selected_lang_code", "en") == "mr"
    return False


def get_localized_district(district_name: str, lang: Optional[str] = None) -> str:
    """Returns the Marathi district name when in Marathi mode, else original."""
    if not district_name or district_name in ["-- Select --", ""]:
        return district_name
    if _is_mr(lang):
        # Direct match
        if district_name in MARATHI_DISTRICTS:
            return MARATHI_DISTRICTS[district_name]
        # Partial match
        clean = district_name.split(" (")[0].strip()
        for k, v in MARATHI_DISTRICTS.items():
            if clean.lower() in k.lower():
                return v
    return district_name


def get_localized_taluka(taluka_name: str, lang: Optional[str] = None) -> str:
    """Returns the Marathi taluka name when in Marathi mode, else original."""
    if not taluka_name or taluka_name in ["-- Select --", ""]:
        return taluka_name
    if taluka_name == "All Talukas":
        return "सर्व तालुके" if _is_mr(lang) else "All Talukas"
    if _is_mr(lang):
        if taluka_name in MARATHI_TALUKAS:
            return MARATHI_TALUKAS[taluka_name]
        # Partial match
        clean = taluka_name.split(" (")[0].strip()
        for k, v in MARATHI_TALUKAS.items():
            if clean.lower() == k.lower():
                return v
    return taluka_name


def get_localized_scheme_name(scheme_name: str, lang: Optional[str] = None) -> str:
    """Returns the localized scheme name."""
    if not scheme_name:
        return ""
    if _is_mr(lang):
        if scheme_name in MARATHI_SCHEME_NAMES:
            return MARATHI_SCHEME_NAMES[scheme_name]
        for k, v in MARATHI_SCHEME_NAMES.items():
            if k.lower() in scheme_name.lower() or scheme_name.lower() in k.lower():
                return v
    return scheme_name


def get_localized_scheme_purpose(scheme_name: str, default_purpose: str = "", lang: Optional[str] = None) -> str:
    """Returns the localized scheme purpose."""
    if _is_mr(lang):
        if scheme_name in MARATHI_SCHEME_PURPOSES:
            return MARATHI_SCHEME_PURPOSES[scheme_name]
        for k, v in MARATHI_SCHEME_PURPOSES.items():
            if k.lower() in scheme_name.lower() or scheme_name.lower() in k.lower():
                return v
    return default_purpose


def get_localized_condition_category(cat: str, lang: Optional[str] = None) -> str:
    """Returns the localized condition category."""
    if not cat:
        return ""
    if _is_mr(lang) and cat in MARATHI_CONDITION_CATEGORIES:
        return MARATHI_CONDITION_CATEGORIES[cat]
    return cat


def get_localized_condition_text(text: str, lang: Optional[str] = None) -> str:
    """Returns the localized condition text."""
    if not text:
        return ""
    if _is_mr(lang):
        if text in MARATHI_CONDITION_TEXTS:
            return MARATHI_CONDITION_TEXTS[text]
        for k, v in MARATHI_CONDITION_TEXTS.items():
            if k.strip().lower() == text.strip().lower():
                return v
    return text


def get_localized_document_name(name: str, lang: Optional[str] = None) -> str:
    """Returns the localized document name."""
    if not name:
        return ""
    if _is_mr(lang):
        if name in MARATHI_DOCUMENTS:
            return MARATHI_DOCUMENTS[name]
        for k, v in MARATHI_DOCUMENTS.items():
            if k.lower() in name.lower() or name.lower() in k.lower():
                return v
    return name


def get_localized_document_desc(desc: str, lang: Optional[str] = None) -> str:
    """Returns the localized document description."""
    if not desc:
        return ""
    if _is_mr(lang):
        if desc in MARATHI_DOCUMENT_DESCRIPTIONS:
            return MARATHI_DOCUMENT_DESCRIPTIONS[desc]
        for k, v in MARATHI_DOCUMENT_DESCRIPTIONS.items():
            if k.strip().lower() == desc.strip().lower():
                return v
    return desc
