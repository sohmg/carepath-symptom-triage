"""Deterministic, educational triage logic. Not clinically validated."""
import re

RED_FLAG_LABELS = {
    "chest_pain": {
        "English": "Chest pain, pressure or tightness",
        "हिन्दी": "सीने में दर्द, दबाव या जकड़न",
        "ಕನ್ನಡ": "ಎದೆ ನೋವು, ಒತ್ತಡ ಅಥವಾ ಬಿಗಿತ"
    },
    "severe_breathing": {
        "English": "Severe difficulty breathing / cannot speak full sentences",
        "हिन्दी": "साँस लेने में बहुत कठिनाई / पूरा वाक्य नहीं बोल पाना",
        "ಕನ್ನಡ": "ತೀವ್ರ ಉಸಿರಾಟದ ತೊಂದರೆ / ಪೂರ್ಣ ವಾಕ್ಯ ಮಾತನಾಡಲು ಆಗದಿರುವುದು"
    },
    "stroke": {
        "English": "Sudden face drooping, arm weakness or slurred speech",
        "हिन्दी": "अचानक चेहरा टेढ़ा होना, हाथ में कमजोरी या बोली लड़खड़ाना",
        "ಕನ್ನಡ": "ಮುಖ ಒಂದು ಕಡೆ ವಾಲುವುದು, ಕೈ ದುರ್ಬಲತೆ ಅಥವಾ ಮಾತು ತೊದಲುವುದು"
    },
    "bleeding": {
        "English": "Heavy bleeding that will not stop, or coughing/vomiting blood",
        "हिन्दी": "बहुत अधिक रक्तस्राव जो रुक नहीं रहा, या खून की उल्टी/खाँसी",
        "ಕನ್ನಡ": "ನಿಲ್ಲದ ತೀವ್ರ ರಕ್ತಸ್ರಾವ ಅಥವಾ ರಕ್ತ ವಾಂತಿ/ಕೆಮ್ಮು"
    },
    "unconscious_seizure": {
        "English": "Loss of consciousness or a seizure / fit",
        "हिन्दी": "बेहोशी या दौरा पड़ना",
        "ಕನ್ನಡ": "ಪ್ರಜ್ಞೆ ತಪ್ಪುವುದು ಅಥವಾ ಸೆಳೆತ / ಫಿಟ್ಸ್"
    },
    "allergic_reaction": {
        "English": "Face, lip or throat swelling with breathing difficulty",
        "हिन्दी": "चेहरे, होंठ या गले में सूजन के साथ साँस लेने में कठिनाई",
        "ಕನ್ನಡ": "ಮುಖ, ತುಟಿ ಅಥವಾ ಗಂಟಲು ಊತದ ಜೊತೆಗೆ ಉಸಿರಾಟದ ತೊಂದರೆ"
    },
    "self_harm": {
        "English": "Thoughts of self-harm or suicide",
        "हिन्दी": "खुद को नुकसान पहुँचाने या आत्महत्या के विचार",
        "ಕನ್ನಡ": "ಸ್ವಯಂ ಹಾನಿ ಅಥವಾ ಆತ್ಮಹತ್ಯೆಯ ಆಲೋಚನೆಗಳು"
    },
    "infant_fever": {
        "English": "Fever in an infant under 3 months",
        "हिन्दी": "3 महीने से कम उम्र के शिशु को बुखार",
        "ಕನ್ನಡ": "3 ತಿಂಗಳಿಗಿಂತ ಕಡಿಮೆ ವಯಸ್ಸಿನ ಶಿಶುವಿಗೆ ಜ್ವರ"
    },
    "pregnancy_bleeding": {
        "English": "Heavy vaginal bleeding or severe abdominal pain during pregnancy",
        "हिन्दी": "गर्भावस्था में बहुत अधिक योनि रक्तस्राव या तेज पेट दर्द",
        "ಕನ್ನಡ": "ಗರ್ಭಾವಸ್ಥೆಯಲ್ಲಿ ತೀವ್ರ ಯೋನಿ ರಕ್ತಸ್ರಾವ ಅಥವಾ ತೀವ್ರ ಹೊಟ್ಟೆ ನೋವು"
    }
}

RED_TEXT = {
    "chest_pain": ["chest pain", "chest pressure", "tightness in chest", "seene mein dard", "सीने में दर्द", "ಎದೆ ನೋವು"],
    "severe_breathing": ["can't breathe", "cannot breathe", "severe difficulty breathing", "can't speak full", "saans nahi", "सांस नहीं", "ಉಸಿರಾಡಲು ಆಗುತ್ತಿಲ್ಲ"],
    "stroke": ["face drooping", "arm weakness", "slurred speech", "चेहरा टेढ़ा", "हाथ में कमजोरी", "ಮಾತು ತೊದಲ"],
    "bleeding": ["heavy bleeding", "won't stop bleeding", "vomiting blood", "coughing blood", "खून की उल्टी", "रक्तस्राव", "ರಕ್ತ ವಾಂತಿ"],
    "unconscious_seizure": ["unconscious", "passed out", "seizure", "fit", "बेहोश", "दौरा", "ಪ್ರಜ್ಞೆ ತಪ್ಪಿ", "ಫಿಟ್ಸ್"],
    "allergic_reaction": ["throat swelling", "face swelling", "lip swelling", "गले में सूजन", "ಮುಖ ಊತ"],
    "self_harm": ["suicidal", "self harm", "kill myself", "खुद को नुकसान", "आत्महत्या", "ಆತ್ಮಹತ್ಯೆ"],
    "infant_fever": ["3 month old fever", "under 3 months fever", "तीन महीने से कम", "ಮೂರು ತಿಂಗಳಿಗಿಂತ ಕಡಿಮೆ"],
    "pregnancy_bleeding": ["pregnant and bleeding", "pregnancy bleeding", "गर्भावस्था में रक्तस्राव", "ಗರ್ಭಾವಸ್ಥೆಯಲ್ಲಿ ರಕ್ತಸ್ರಾವ"]
}

def detect_text_red_flags(text):
    text = (text or "").lower()
    found = []
    for key, phrases in RED_TEXT.items():
        if any(p.lower() in text for p in phrases):
            found.append(key)
    return found

def assess(data):
    """Emergency rules always override scoring. Scores are illustrative only."""
    text_flags = detect_text_red_flags(data.get("free_text", ""))
    flags = list(dict.fromkeys((data.get("red_flags") or []) + text_flags))
    if flags or data.get("red_flag_yes"):
        return {
            "level": "Emergency", "score": None, "flags": flags,
            "reason": "You indicated an emergency warning sign may be present. Immediate professional assessment is the safest next step. The scoring stage was bypassed.",
            "next_steps": [
                "Call 112 (national emergency) or 108 (ambulance) in India now, or go to the nearest emergency department.",
                "Do not leave the person alone. Do not drive yourself if unwell.",
                "Do not delay emergency care to continue using this prototype."
            ],
            "warning": "Any worsening, new breathing difficulty, fainting, severe pain or other alarming change requires immediate emergency help."
        }

    score = 0
    reasons = []
    severity = int(data.get("severity", 4))
    score += max(0, severity - 2)
    if severity >= 8: reasons.append("The reported symptom severity is high.")
    duration = data.get("duration", "Less than 24 hours")
    duration_points = {"Less than 24 hours": 0, "1–2 days": 1, "3–5 days": 2, "More than 5 days": 3}
    score += duration_points.get(duration, 1)
    if duration_points.get(duration, 0) >= 2: reasons.append("Symptoms have continued for several days.")
    age = data.get("age", "Adult (18–64)")
    if age in ("Infant (under 1)", "Young child (1–4)", "Older adult (65+)"):
        score += 3
        reasons.append("The age group receives additional caution.")
    elif age == "Child (5–17)":
        score += 1
    risk = data.get("risk", [])
    score += min(6, len(risk) * 2)
    if risk: reasons.append("One or more reported risk conditions increase the need for professional review.")
    if data.get("worsening") == "Yes":
        score += 3
        reasons.append("Symptoms are getting worse.")
    elif data.get("worsening") == "Not sure":
        score += 2
        reasons.append("The symptom trend is uncertain, so the advice is more cautious.")
    if data.get("uncertain"):
        score += 2
        reasons.append("An important answer is uncertain, so the system applies a safety margin.")

    if score >= 11:
        level = "Hospital"
    elif score >= 5:
        level = "Clinic"
    else:
        level = "Self-care"

    # Safety-first: unknown/unclear symptom description cannot be classified as low urgency.
    if not data.get("symptoms") and data.get("free_text", "").strip():
        if level == "Self-care":
            level = "Clinic"
            reasons.append("The symptom description could not be reliably categorised; professional review is safer.")

    if not reasons:
        reasons.append("No emergency warning sign was selected. Based on the answers provided, the reported severity and duration do not cross the prototype's higher urgency thresholds.")
    advice = {
        "Emergency": ["Call 112 or 108 immediately or go to the nearest emergency department.", "Do not travel alone or drive yourself if unwell."],
        "Hospital": ["Visit a hospital today for an in-person medical assessment.", "If symptoms worsen or a warning sign appears, seek emergency care."],
        "Clinic": ["Arrange a clinic or general-physician visit within 24–48 hours.", "Seek help sooner if symptoms worsen."],
        "Self-care": ["Rest, drink fluids if you can, and monitor how you feel.", "Contact a healthcare professional if symptoms persist, worsen, or concern you."]
    }
    return {
        "level": level, "score": score, "flags": [],
        "reason": " ".join(reasons),
        "next_steps": advice[level],
        "warning": "Seek urgent help for chest pain, severe breathing difficulty, sudden weakness or speech changes, heavy bleeding, fainting, seizures, or any rapidly worsening symptom."
    }

def translate_result(result, language):
    """Translate fixed result templates. Reason text stays factual and English in this prototype."""
    if language == "English":
        return {"level": result["level"], "summary": {
            "Emergency":"A warning sign was identified. Get emergency help now.",
            "Hospital":"Please seek same-day hospital assessment.",
            "Clinic":"Arrange a clinician review within 24–48 hours.",
            "Self-care":"Monitor symptoms and seek help if they persist or worsen."
        }[result["level"]], "reason": result["reason"], "next_steps": result["next_steps"], "warning": result["warning"]}
    labels = {
        "हिन्दी": {
            "Emergency":"आपातकालीन सहायता अभी लें", "Hospital":"आज ही अस्पताल में जाँच कराएँ",
            "Clinic":"24–48 घंटे में डॉक्टर से मिलें", "Self-care":"लक्षणों पर नज़र रखें"
        },
        "ಕನ್ನಡ": {
            "Emergency":"ಈಗಲೇ ತುರ್ತು ಸಹಾಯ ಪಡೆಯಿರಿ", "Hospital":"ಇಂದೇ ಆಸ್ಪತ್ರೆಯಲ್ಲಿ ಪರಿಶೀಲನೆ ಮಾಡಿಸಿ",
            "Clinic":"24–48 ಗಂಟೆಗಳಲ್ಲಿ ವೈದ್ಯರನ್ನು ಭೇಟಿ ಮಾಡಿ", "Self-care":"ಲಕ್ಷಣಗಳನ್ನು ಗಮನಿಸಿ"
        }
    }
    if language == "हिन्दी":
        steps = {
            "Emergency":["भारत में अभी 112 या 108 पर कॉल करें या निकटतम आपातकालीन विभाग जाएँ।","व्यक्ति को अकेला न छोड़ें। स्वयं वाहन न चलाएँ।","इस ऐप का उपयोग जारी रखने के लिए आपातकालीन सहायता में देरी न करें।"],
            "Hospital":["आज ही अस्पताल में व्यक्तिगत चिकित्सकीय जाँच कराएँ।","लक्षण बिगड़ें या चेतावनी संकेत दिखें तो आपातकालीन सहायता लें।"],
            "Clinic":["24–48 घंटे में क्लिनिक या सामान्य चिकित्सक से मिलने का समय लें।","लक्षण बिगड़ें तो जल्दी सहायता लें।"],
            "Self-care":["आराम करें, संभव हो तो पर्याप्त तरल लें और लक्षणों पर नज़र रखें।","लक्षण बने रहें, बिगड़ें या चिंता हो तो डॉक्टर से संपर्क करें।"]
        }
        reason = "आपके दिए गए उत्तरों के आधार पर यह सुझाव दिया गया है। यह निदान नहीं है।"
        warning = "सीने में दर्द, साँस लेने में गंभीर कठिनाई, अचानक कमजोरी या बोलने में परेशानी, अधिक रक्तस्राव, बेहोशी या तेजी से बिगड़ते लक्षण हों तो तुरंत सहायता लें।"
    else:
        steps = {
            "Emergency":["ಭಾರತದಲ್ಲಿ ಈಗಲೇ 112 ಅಥವಾ 108 ಗೆ ಕರೆ ಮಾಡಿ ಅಥವಾ ಹತ್ತಿರದ ತುರ್ತು ಚಿಕಿತ್ಸಾ ವಿಭಾಗಕ್ಕೆ ಹೋಗಿ.","ವ್ಯಕ್ತಿಯನ್ನು ಒಬ್ಬರನ್ನೇ ಬಿಡಬೇಡಿ. ನಿಮಗೆ ಅಸ್ವಸ್ಥತೆಯಿದ್ದರೆ ವಾಹನ ಚಲಾಯಿಸಬೇಡಿ.","ಈ ಆ್ಯಪ್ ಮುಂದುವರಿಸಲು ತುರ್ತು ಚಿಕಿತ್ಸೆಯನ್ನು ವಿಳಂಬ ಮಾಡಬೇಡಿ."],
            "Hospital":["ಇಂದೇ ಆಸ್ಪತ್ರೆಯಲ್ಲಿ ವೈದ್ಯಕೀಯ ಪರಿಶೀಲನೆ ಮಾಡಿಸಿಕೊಳ್ಳಿ.","ಲಕ್ಷಣಗಳು ಹೆಚ್ಚಾದರೆ ಅಥವಾ ಎಚ್ಚರಿಕೆ ಸೂಚನೆ ಕಂಡುಬಂದರೆ ತುರ್ತು ಸಹಾಯ ಪಡೆಯಿರಿ."],
            "Clinic":["24–48 ಗಂಟೆಗಳಲ್ಲಿ ಕ್ಲಿನಿಕ್ ಅಥವಾ ಸಾಮಾನ್ಯ ವೈದ್ಯರನ್ನು ಭೇಟಿ ಮಾಡಿ.","ಲಕ್ಷಣಗಳು ಹೆಚ್ಚಾದರೆ ಬೇಗ ಸಹಾಯ ಪಡೆಯಿರಿ."],
            "Self-care":["ವಿಶ್ರಾಂತಿ ಪಡೆಯಿರಿ, ಸಾಧ್ಯವಾದರೆ ದ್ರವಪದಾರ್ಥಗಳನ್ನು ಸೇವಿಸಿ ಮತ್ತು ಲಕ್ಷಣಗಳನ್ನು ಗಮನಿಸಿ.","ಲಕ್ಷಣಗಳು ಮುಂದುವರಿದರೆ ಅಥವಾ ಹೆಚ್ಚಾದರೆ ವೈದ್ಯರನ್ನು ಸಂಪರ್ಕಿಸಿ."]
        }
        reason = "ನೀವು ನೀಡಿದ ಉತ್ತರಗಳ ಆಧಾರದ ಮೇಲೆ ಈ ಮಾರ್ಗದರ್ಶನ ನೀಡಲಾಗಿದೆ. ಇದು ರೋಗನಿರ್ಣಯವಲ್ಲ."
        warning = "ಎದೆ ನೋವು, ತೀವ್ರ ಉಸಿರಾಟದ ತೊಂದರೆ, ಹಠಾತ್ ದುರ್ಬಲತೆ ಅಥವಾ ಮಾತಿನ ತೊಂದರೆ, ತೀವ್ರ ರಕ್ತಸ್ರಾವ, ಪ್ರಜ್ಞೆ ತಪ್ಪುವುದು ಅಥವಾ ವೇಗವಾಗಿ ಹೆಚ್ಚಾಗುವ ಲಕ್ಷಣಗಳಿದ್ದರೆ ತಕ್ಷಣ ಸಹಾಯ ಪಡೆಯಿರಿ."
    return {"level": labels[language][result["level"]], "summary": labels[language][result["level"]], "reason": reason, "next_steps": steps[result["level"]], "warning": warning}
