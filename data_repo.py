# data_repo.py

def get_translations():
    return {
        "en": {
            "app_name": "RAHAT",
            "tagline": "Rural Access to Healthcare through Advanced Tech",
            "menu": {
                "voice_assistant": "🎙️ Voice Helper",
                "symptom_checker": "🔍 Symptom Checker",
                "asha_workers": "👥 ASHA Workers",
            },
        },
        "hi": {
            "app_name": "राहत",
            "tagline": "उन्नत तकनीक के माध्यम से ग्रामीण स्वास्थ्य सेवा",
            "menu": {
                "voice_assistant": "🎙️ वॉयस असिस्टेंट",
                "symptom_checker": "🔍 लक्षण जांच",
                "asha_workers": "👥 आशा कार्यकर्ता",
            },
        },
    }

def get_symptoms():
    return {
        "en": ["Fever", "Cough", "Headache", "Body Pain", "Fatigue", "Vomiting", "Diarrhea", "Stomach Pain", "Breathing Difficulty"],
        "hi": ["बुखार", "खांसी", "सिरदर्द", "शरीर दर्द", "थकान", "उल्टी", "दस्त", "पेट दर्द", "सांस लेने में दिक्कत"]
    }

def get_asha_workers():
    return [
        {"id": 1, "name": "Radha Devi", "village": "Rampur", "phone": "+919876543210", "available": True},
        {"id": 2, "name": "Sunita Sharma", "village": "Sitapur", "phone": "+919876543211", "available": True},
        {"id": 3, "name": "Meera Singh", "village": "Govindpur", "phone": "+919876543212", "available": False},
    ]

def get_conditions():
    """
    Database of conditions with Village-Friendly / Ayurvedic remedies.
    """
    return [
        {
            # EMERGENCY CONDITION
            "id": "severe_resp",
            "keywords": ["breathing", "chest pain", "asthma", "sans", "breath", "dam ghutna"], 
            "severity": "severe",
            "en": {
                "name": "Severe Respiratory Distress", 
                "advice": "This is serious. Do not rely on home remedies. Sit the person upright to help breathing and take them to the hospital immediately."
            },
            "hi": {
                "name": "गंभीर सांस की समस्या", 
                "advice": "यह गंभीर है। घरेलू नुस्खों के भरोसे न रहें। मरीज को सीधा बैठाएं ताकि सांस लेने में आसानी हो और तुरंत अस्पताल ले जाएं।"
            }
        },
        {
            # COLD / COUGH / FLU - Traditional Kadha & Steam
            "id": "flu",
            "keywords": ["fever", "cough", "cold", "sore throat", "bukhar", "khansi", "jukam", "gala"], 
            "severity": "mild",
            "en": {
                "name": "Viral Cold & Cough", 
                "advice": "1. Drink Kadha made of Tulsi, Ginger, Black Pepper, and Jaggery. \n2. Gargle with warm salt water. \n3. Take steam. \n4. Drink Turmeric Milk (Haldi Doodh) at night."
            },
            "hi": {
                "name": "सर्दी, खांसी और जुकाम", 
                "advice": "1. तुलसी, अदरक, काली मिर्च और गुड़ का काढ़ा बनाकर पिएं। \n2. गरम पानी में नमक डालकर गरारे करें। \n3. भाप लें। \n4. रात को सोने से पहले हल्दी वाला दूध पिएं।"
            }
        },
        {
            # STOMACH ISSUES - Jeera, Ajwain, Curd
            "id": "stomach",
            "keywords": ["stomach", "pain", "vomiting", "diarrhea", "gas", "pet", "dard", "ulti", "dast", "acidity"], 
            "severity": "moderate",
            "en": {
                "name": "Stomach Infection / Gas", 
                "advice": "1. Chew roasted Cumin (Jeera) and Carom seeds (Ajwain) with warm water. \n2. Eat light Khichdi with Curd (Dahi). \n3. Drink water boiled with Mint (Pudina). \n4. Avoid milk tea and spicy food."
            },
            "hi": {
                "name": "पेट दर्द / गैस / दस्त", 
                "advice": "1. भुना हुआ जीरा और अजवाइन गरम पानी के साथ लें। \n2. दही के साथ हल्की खिचड़ी खाएं। \n3. पुदीने का उबाला हुआ पानी पिएं। \n4. दूध वाली चाय और मसालेदार खाने से बचें।"
            }
        },
        {
            # BODY PAIN / FATIGUE - Oil Massage & Turmeric
            "id": "body_pain",
            "keywords": ["body pain", "ache", "joint", "tired", "thakan", "dard", "badan"], 
            "severity": "mild",
            "en": {
                "name": "Body Ache & Fatigue", 
                "advice": "1. Massage affected areas with warm Mustard Oil (Sarson tel) mixed with Garlic. \n2. Drink hot Turmeric Milk. \n3. Rest is the best medicine."
            },
            "hi": {
                "name": "बदन दर्द और थकान", 
                "advice": "1. गरम सरसों के तेल में लहसुन पकाकर मालिश करें। \n2. गरम हल्दी वाला दूध पिएं। \n3. भारी काम न करें और पूरा आराम करें।"
            }
        },
        {
            # HEADACHE - Ginger Tea & Massage
            "id": "headache",
            "keywords": ["headache", "head", "sar", "sir", "dard"], 
            "severity": "mild",
            "en": {
                "name": "Headache", 
                "advice": "1. Drink strong Ginger Tea (Adrak wali chai). \n2. Apply a paste of Clove (Laung) or Sandalwood on the forehead. \n3. Massage the head with cool oil."
            },
            "hi": {
                "name": "सिरदर्द", 
                "advice": "1. अदरक वाली कड़क चाय पिएं। \n2. माथे पर लौंग या चंदन का लेप लगाएं। \n3. ठंडे तेल से सिर की मालिश करें।"
            }
        }
    ]