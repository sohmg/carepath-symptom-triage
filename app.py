import streamlit as st
from location_services import render_hospital_finder
from triage_engine import assess, RED_FLAG_LABELS, translate_result

st.set_page_config(page_title="CarePath | Symptom Triage", page_icon=None, layout="wide", initial_sidebar_state="collapsed")

COPY = {
    "English": {
        "eyebrow": "E-13 • HEALTHCARE INNOVATION",
        "title": "Know where to go.\nKnow when to go.",
        "subtitle": "A calm, multilingual guide to the right level of care — without diagnosing.",
        "disclaimer": "This prototype is for educational demonstration only. It is not a medical device, diagnosis, or substitute for professional care. If you think someone may be in immediate danger, call emergency services now.",
        "start": "Symptom check",
        "about": "How it works",
        "emergency": "Emergency help",
        "language": "Choose your language",
        "symptoms": "What are you experiencing?",
        "symptoms_help": "Choose all that apply.",
        
        "duration": "How long have you had these symptoms?",
        "severity": "How severe do they feel? (1 = mild, 10 = worst)",
        "age": "Who is this for?",
        "risk": "Do any of these apply?",
        "worse": "Are symptoms getting worse?",
        "unsure": "Are you unsure about any important answer?",
        "red_title": "First, check for emergency warning signs",
        "red_help": "If any item is happening now, select it. If you are unsure, choose “Not sure” below.",
        "red_flags": "Are any of these happening right now?",
        "none": "None of these",
        "not_sure": "Not sure",
        "submit": "Get care guidance",
        "reset": "Start over",
        "result": "Your care guidance",
        "reason": "Why this level?",
        "next": "What to do next",
        "watch": "Watch for these warning signs",
        "urgent_note": "If symptoms worsen or you feel unsafe, seek urgent medical help.",
        "privacy": "Privacy-first: this demo does not ask for your name, phone number, or address, and does not save your answers.",
        "footer": "CAREPATH • STUDENT PROTOTYPE • NOT CLINICALLY VALIDATED",
        "missing": "Please choose at least one symptom to continue.",
        "about_title": "A safety-first approach",
        "about_body": "Your answers are checked against a fixed emergency-warning list before an urgency score is considered. If a warning sign is selected, the system escalates immediately. Otherwise, it considers severity, duration, age, risk factors and uncertainty.",
        "helpline": "India emergency numbers",
        "call": "Call 112 (national emergency) or 108 (ambulance) in India.",
        "no_diagnosis": "We do not identify diseases, recommend medicines, or provide doses."
    },
    "हिन्दी": {
        "eyebrow": "E-13 • स्वास्थ्य नवाचार",
        "title": "कहाँ जाना है,\nकब जाना है।",
        "subtitle": "सही स्तर की चिकित्सा सहायता चुनने में मदद — बिना बीमारी का निदान किए।",
        "disclaimer": "यह केवल शैक्षणिक प्रदर्शन के लिए बनाया गया प्रोटोटाइप है। यह डॉक्टर की सलाह या आपातकालीन सेवा का विकल्प नहीं है। तुरंत खतरा हो तो अभी आपातकालीन सेवा को कॉल करें।",
        "start": "लक्षण जाँच",
        "about": "यह कैसे काम करता है",
        "emergency": "आपातकालीन सहायता",
        "language": "अपनी भाषा चुनें",
        "symptoms": "आपको क्या परेशानी हो रही है?",
        "symptoms_help": "लागू होने वाले सभी विकल्प चुनें।",
        "duration": "ये लक्षण कितने समय से हैं?",
        "severity": "लक्षण कितने गंभीर हैं? (1 = हल्के, 10 = बहुत गंभीर)",
        "age": "यह किसके लिए है?",
        "risk": "क्या इनमें से कुछ लागू होता है?",
        "worse": "क्या लक्षण बढ़ रहे हैं?",
        "unsure": "क्या किसी महत्वपूर्ण उत्तर के बारे में आप अनिश्चित हैं?",
        "red_title": "पहले आपातकालीन चेतावनी संकेत जाँचें",
        "red_help": "यदि इनमें से कोई संकेत अभी हो रहा है, तो उसे चुनें।",
        "red_flags": "क्या इनमें से कोई संकेत अभी मौजूद है?",
        "none": "इनमें से कोई नहीं",
        "not_sure": "पक्का नहीं",
        "submit": "सहायता का स्तर देखें",
        "reset": "फिर से शुरू करें",
        "result": "आपके लिए सहायता का सुझाव",
        "reason": "यह स्तर क्यों?",
        "next": "अब क्या करें",
        "watch": "इन चेतावनी संकेतों पर ध्यान दें",
        "urgent_note": "लक्षण बिगड़ें या असुरक्षित महसूस हो तो तुरंत चिकित्सा सहायता लें।",
        "privacy": "गोपनीयता: यह डेमो आपका नाम, फोन या पता नहीं माँगता और उत्तर सेव नहीं करता।",
        "footer": "CAREPATH • छात्र प्रोटोटाइप • चिकित्सकीय रूप से सत्यापित नहीं",
        "missing": "आगे बढ़ने के लिए कम से कम एक लक्षण चुनें।",
        "about_title": "सुरक्षा सबसे पहले",
        "about_body": "स्कोर देखने से पहले उत्तरों को आपातकालीन चेतावनी संकेतों से जाँचा जाता है। कोई संकेत मिलने पर तुरंत उच्चतम स्तर की सलाह दी जाती है। अन्यथा गंभीरता, अवधि, उम्र, जोखिम और अनिश्चितता देखी जाती है।",
        "helpline": "भारत के आपातकालीन नंबर",
        "call": "भारत में 112 (राष्ट्रीय आपातकाल) या 108 (एम्बुलेंस) पर कॉल करें।",
        "no_diagnosis": "हम बीमारी का नाम नहीं बताते और दवाएँ या खुराक नहीं सुझाते।"
    },
    "ಕನ್ನಡ": {
        "eyebrow": "E-13 • ಆರೋಗ್ಯ ನವೀನತೆ",
        "title": "ಎಲ್ಲಿ ಹೋಗಬೇಕು,\nಯಾವಾಗ ಹೋಗಬೇಕು.",
        "subtitle": "ರೋಗನಿರ್ಣಯ ಮಾಡದೆ ಸರಿಯಾದ ಆರೈಕೆಯ ಮಟ್ಟವನ್ನು ಆಯ್ಕೆ ಮಾಡಲು ಸಹಾಯ.",
        "disclaimer": "ಇದು ಶೈಕ್ಷಣಿಕ ಪ್ರದರ್ಶನಕ್ಕಾಗಿ ನಿರ್ಮಿಸಿದ ಮಾದರಿ ಮಾತ್ರ. ಇದು ವೈದ್ಯಕೀಯ ಸಲಹೆ ಅಥವಾ ತುರ್ತು ಸೇವೆಗೆ ಪರ್ಯಾಯವಲ್ಲ. ತಕ್ಷಣದ ಅಪಾಯವಿದ್ದರೆ ತುರ್ತು ಸೇವೆಗೆ ಕರೆ ಮಾಡಿ.",
        "start": "ಲಕ್ಷಣ ಪರಿಶೀಲನೆ",
        "about": "ಇದು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ",
        "emergency": "ತುರ್ತು ಸಹಾಯ",
        "language": "ನಿಮ್ಮ ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "symptoms": "ನಿಮಗೆ ಯಾವ ತೊಂದರೆಗಳಿವೆ?",
        "symptoms_help": "ಅನ್ವಯಿಸುವ ಎಲ್ಲವನ್ನೂ ಆಯ್ಕೆಮಾಡಿ.",
        "duration": "ಈ ಲಕ್ಷಣಗಳು ಎಷ್ಟು ದಿನಗಳಿಂದ ಇವೆ?",
        "severity": "ಲಕ್ಷಣಗಳ ತೀವ್ರತೆ ಎಷ್ಟು? (1 = ಕಡಿಮೆ, 10 = ಅತ್ಯಧಿಕ)",
        "age": "ಇದು ಯಾರಿಗಾಗಿ?",
        "risk": "ಇವುಗಳಲ್ಲಿ ಯಾವುದಾದರೂ ಅನ್ವಯಿಸುತ್ತದೆಯೇ?",
        "worse": "ಲಕ್ಷಣಗಳು ಹೆಚ್ಚಾಗುತ್ತಿವೆಯೇ?",
        "unsure": "ಯಾವುದೇ ಪ್ರಮುಖ ಉತ್ತರದ ಬಗ್ಗೆ ನಿಮಗೆ ಖಚಿತವಿಲ್ಲವೇ?",
        "red_title": "ಮೊದಲು ತುರ್ತು ಎಚ್ಚರಿಕೆ ಸೂಚನೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ",
        "red_help": "ಈಗ ಯಾವುದಾದರೂ ಸೂಚನೆ ಇದ್ದರೆ ಅದನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
        "red_flags": "ಈಗ ಇವುಗಳಲ್ಲಿ ಯಾವುದಾದರೂ ಇದೆಯೇ?",
        "none": "ಇವುಗಳಲ್ಲಿ ಯಾವುದೂ ಇಲ್ಲ",
        "not_sure": "ಖಚಿತವಿಲ್ಲ",
        "submit": "ಆರೈಕೆ ಮಾರ್ಗದರ್ಶನ ಪಡೆಯಿರಿ",
        "reset": "ಮತ್ತೆ ಪ್ರಾರಂಭಿಸಿ",
        "result": "ನಿಮ್ಮ ಆರೈಕೆ ಮಾರ್ಗದರ್ಶನ",
        "reason": "ಈ ಮಟ್ಟ ಏಕೆ?",
        "next": "ಮುಂದೆ ಏನು ಮಾಡಬೇಕು",
        "watch": "ಈ ಎಚ್ಚರಿಕೆ ಸೂಚನೆಗಳನ್ನು ಗಮನಿಸಿ",
        "urgent_note": "ಲಕ್ಷಣಗಳು ಹೆಚ್ಚಾದರೆ ಅಥವಾ ಅಸುರಕ್ಷಿತವೆನಿಸಿದರೆ ತಕ್ಷಣ ವೈದ್ಯಕೀಯ ಸಹಾಯ ಪಡೆಯಿರಿ.",
        "privacy": "ಗೌಪ್ಯತೆ: ಈ ಡೆಮೊ ನಿಮ್ಮ ಹೆಸರು, ಫೋನ್ ಅಥವಾ ವಿಳಾಸವನ್ನು ಕೇಳುವುದಿಲ್ಲ ಅಥವಾ ಉಳಿಸುವುದಿಲ್ಲ.",
        "footer": "CAREPATH • ವಿದ್ಯಾರ್ಥಿ ಮಾದರಿ • ವೈದ್ಯಕೀಯವಾಗಿ ದೃಢೀಕರಿಸಿಲ್ಲ",
        "missing": "ಮುಂದುವರಿಸಲು ಕನಿಷ್ಠ ಒಂದು ಲಕ್ಷಣವನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
        "about_title": "ಸುರಕ್ಷತೆಗೆ ಮೊದಲ ಆದ್ಯತೆ",
        "about_body": "ಸ್ಕೋರ್ ಲೆಕ್ಕಿಸುವ ಮೊದಲು ಉತ್ತರಗಳನ್ನು ತುರ್ತು ಎಚ್ಚರಿಕೆ ಸೂಚನೆಗಳೊಂದಿಗೆ ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ. ಸೂಚನೆ ಕಂಡುಬಂದರೆ ತಕ್ಷಣ ತುರ್ತು ಮಟ್ಟಕ್ಕೆ ಏರಿಸಲಾಗುತ್ತದೆ. ಇಲ್ಲದಿದ್ದರೆ ತೀವ್ರತೆ, ಅವಧಿ, ವಯಸ್ಸು, ಅಪಾಯದ ಅಂಶಗಳು ಮತ್ತು ಅನಿಶ್ಚಿತತೆಯನ್ನು ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ.",
        "helpline": "ಭಾರತದ ತುರ್ತು ಸಂಖ್ಯೆಗಳು",
        "call": "ಭಾರತದಲ್ಲಿ 112 (ರಾಷ್ಟ್ರೀಯ ತುರ್ತು) ಅಥವಾ 108 (ಆಂಬ್ಯುಲೆನ್ಸ್) ಗೆ ಕರೆ ಮಾಡಿ.",
        "no_diagnosis": "ನಾವು ರೋಗನಿರ್ಣಯ ಮಾಡುವುದಿಲ್ಲ ಅಥವಾ ಔಷಧಿ/ಪ್ರಮಾಣ ಸೂಚಿಸುವುದಿಲ್ಲ."
    }
}

SYMPTOMS = ["Fever", "Cough / sore throat", "Headache", "Abdominal pain", "Vomiting", "Diarrhoea", "Injury / wound", "Rash", "Breathing discomfort"]
SYMPTOM_HI = ["बुखार", "खाँसी / गले में दर्द", "सिरदर्द", "पेट दर्द", "उल्टी", "दस्त", "चोट / घाव", "त्वचा पर चकत्ते", "साँस लेने में परेशानी"]
SYMPTOM_KN = ["ಜ್ವರ", "ಕೆಮ್ಮು / ಗಂಟಲು ನೋವು", "ತಲೆನೋವು", "ಹೊಟ್ಟೆ ನೋವು", "ವಾಂತಿ", "ಅತಿಸಾರ", "ಗಾಯ", "ಚರ್ಮದ ದದ್ದು", "ಉಸಿರಾಟದ ತೊಂದರೆ"]
RED_KEYS = list(RED_FLAG_LABELS.keys())

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');
:root{--bg:#000;--panel:#0b0b10;--panel2:#111018;--ink:#f7f4fa;--muted:#aaa3b4;--line:#292431;--pink:#ff3d9a;--purple:#a56bff;--lav:#d9c2ff}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;color:var(--ink)!important}
.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"]{background:#000!important;color:var(--ink)!important}

[data-testid="stHeader"] {
    background: transparent !important;
    backdrop-filter: none !important;
    -webkit-backdrop-filter: none !important;
    box-shadow: none !important;
    border: none !important;
}

[data-testid="stToolbar"]{right:1rem}

/* Hide Streamlit Deploy button */
[data-testid="stDeployButton"] {
    display: none !important;
}

/* Keep the header clean */
[data-testid="stHeader"] {
    background: transparent !important;
}

/* Hide default Streamlit menu */
#MainMenu {
    visibility: hidden !important;
}

.block-container{max-width:none!important;width:100%!important;padding:1.05rem clamp(18px,3vw,58px) 2.5rem!important}
#MainMenu,footer{visibility:hidden}
.brandbar{display:flex;align-items:center;justify-content:space-between;padding:.25rem .1rem 1.1rem;border-bottom:1px solid #211b29;margin-bottom:1.2rem}
.brandname{font:800 1.15rem Manrope,sans-serif;letter-spacing:1.8px;color:#fff}
.brandname span{color:var(--pink)}
.brandmeta{font:500 .68rem 'DM Mono',monospace;letter-spacing:1.2px;color:#82798d}
.language-wrap{background:linear-gradient(110deg,#130a16,#100c1b);border:1px solid #38233f;border-radius:18px;padding:1rem 1.2rem 1.05rem;margin:0 auto 1.2rem;max-width:780px;text-align:center;box-shadow:0 0 35px #a56bff12}
.language-kicker{font:500 .68rem 'DM Mono',monospace;letter-spacing:2px;color:#d6a7ff;text-transform:uppercase;margin-bottom:.2rem}
.language-title{font:700 1.05rem Manrope,sans-serif;color:#fff}
.hero{background:radial-gradient(ellipse at 85% 10%,#4b16402b 0%,transparent 34%),linear-gradient(112deg,#0b0a10 0%,#100b17 55%,#160b1d 100%);
 border:1px solid #332039;padding:clamp(2rem,4vw,4.2rem);border-radius:28px;position:relative;overflow:hidden;
 box-shadow:0 18px 70px #a52e8c13;animation:riseIn .65s cubic-bezier(.2,.8,.2,1) both}
.hero:before{content:'';position:absolute;width:500px;height:500px;right:-130px;top:-280px;border-radius:50%;background:radial-gradient(circle,#ff3d9a24 0%,#a56bff14 45%,transparent 70%);animation:orb 9s ease-in-out infinite alternate}
.hero:after{content:'+';position:absolute;right:7%;top:13%;font-size:150px;color:#ff3d9a18;font-weight:300;animation:pulseGlow 4s ease-in-out infinite}
.eyebrow{letter-spacing:2.4px;font:500 .7rem 'DM Mono',monospace;color:#ff7cba;position:relative;z-index:1}
.hero h1{font-family:Manrope,sans-serif;font-size:clamp(2.3rem,5vw,4.6rem);line-height:1.04;color:#fff!important;margin:.85rem 0;font-weight:800;white-space:pre-line;position:relative;z-index:1;letter-spacing:-2px;max-width:1000px}
.hero p{color:#c5bacd!important;max-width:850px;font-size:clamp(1rem,1.4vw,1.2rem);position:relative;z-index:1}
.pill{display:inline-flex;align-items:center;background:#241126;border:1px solid #71335f;padding:.48rem .85rem;border-radius:99px;font-size:.75rem;color:#ff9dce!important;font-weight:700;margin-top:.6rem;position:relative;z-index:1}
.notice{background:#17101a;border:1px solid #50304a;border-left:4px solid var(--pink);border-radius:13px;padding:1rem 1.15rem;color:#ead7e5!important;font-size:.88rem;margin:1rem 0 1.3rem;animation:fadeIn .7s .12s both}
.section-head{font-family:Manrope,sans-serif;color:#fff!important;font-weight:800;font-size:1.45rem;margin:1.25rem 0 .25rem}
.muted{color:var(--muted)!important;font-size:.9rem}
.result{border-radius:22px;padding:1.8rem;border:1px solid #392642;background:linear-gradient(145deg,#110d16,#09080c);box-shadow:0 14px 45px #0008;animation:riseIn .55s both}
.result h2{font-family:Manrope,sans-serif;margin:.25rem 0}
.smallcap{font:500 .7rem 'DM Mono',monospace;letter-spacing:1.5px;color:#c4a3d6!important}
[data-testid="stForm"]{border:1px solid #302537!important;border-radius:22px!important;padding:clamp(1rem,2vw,2rem)!important;background:linear-gradient(145deg,#0d0b11,#08080b)!important;box-shadow:0 12px 45px #0008}
.stMarkdown p,.stMarkdown li,[data-testid="stWidgetLabel"] p,[data-testid="stWidgetLabel"] label{color:#e9e2ed!important}
[data-testid="stTextInput"] input,[data-testid="stTextArea"] textarea,[data-baseweb="select"]>div{background:#08070b!important;color:#fff!important;border:1px solid #45334b!important;border-radius:12px!important}
[data-baseweb="select"] *{color:#fff!important}
[data-testid="stCheckbox"] label,[data-testid="stRadio"] label{color:#e8dfed!important}
div.stButton>button[kind="primary"],button[kind="primary"]{background:linear-gradient(100deg,#ff3d9a,#a56bff)!important;color:#fff!important;border:0!important;border-radius:12px!important;padding:.78rem 1.3rem!important;font-weight:800!important;box-shadow:0 0 0 1px #ff3d9a33,0 8px 28px #a52e8c35!important;transition:transform .18s,box-shadow .18s!important}
div.stButton>button[kind="primary"]:hover{transform:translateY(-2px);box-shadow:0 0 28px #ff3d9a77!important}
div.stButton>button:not([kind="primary"]){background:#121019!important;color:#f2eafa!important;border:1px solid #3b2b46!important;border-radius:12px!important}
[data-testid="stTabs"] button{color:#a99caf!important;font-weight:700!important}
[data-testid="stTabs"] button[aria-selected="true"]{color:#ff72b5!important;border-bottom-color:#ff3d9a!important}
[data-testid="stAlert"]{border-radius:14px!important}
[data-testid="stAlert"] p{color:inherit!important}
[data-testid="stExpander"]{border:1px solid #302537!important;border-radius:14px!important;background:#0c0a10!important}
div[data-testid="stCaptionContainer"] p{color:#8f8498!important}
[data-testid="stChatMessage"]{background:#0d0b12!important;border:1px solid #302337!important;border-radius:18px!important;padding:1rem 1.15rem!important;margin:.65rem 0!important}
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p{color:#f1eaf4!important}
[data-testid="stRadio"]>div{justify-content:center;gap:1rem}
[data-testid="stRadio"] label{background:#15101b;border:1px solid #4a3153;padding:.55rem 1.2rem;border-radius:12px;min-width:130px;justify-content:center}
[data-testid="stRadio"] label:has(input:checked){border-color:#ff3d9a;background:#2a1024;box-shadow:0 0 18px #ff3d9a25}
hr{border-color:#29212f!important}
@keyframes riseIn{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:translateY(0)}}
@keyframes fadeIn{from{opacity:0}to{opacity:1}}
@keyframes orb{from{transform:translate(0,0) scale(.94)}to{transform:translate(-35px,25px) scale(1.12)}}
@keyframes pulseGlow{0%,100%{opacity:.25;transform:scale(.96)}50%{opacity:.7;transform:scale(1.04)}}
@media(max-width:700px){.hero{padding:2rem 1.35rem;border-radius:20px}.hero:after{right:2%;font-size:85px;top:24%}.block-container{padding-left:12px!important;padding-right:12px!important}[data-testid="stRadio"] label{min-width:auto;padding:.45rem .65rem}}

/* Centered language switch: hover fill sweeps from pink to violet. */
div[data-testid="stHorizontalBlock"] div.stButton>button{
 min-height:48px;font-weight:700!important;letter-spacing:.2px;
 background:linear-gradient(100deg,#0f0c14 0%,#0f0c14 50%,#24102a 50%,#24102a 100%)!important;
 background-size:220% 100%!important;background-position:0 0!important;
 transition:background-position .35s ease,border-color .25s ease,transform .2s ease,box-shadow .25s ease!important;
}
div[data-testid="stHorizontalBlock"] div.stButton>button:hover{
 background:linear-gradient(100deg,#ff3d9a,#a56bff)!important;
 color:#fff!important;border-color:#ff6bb5!important;transform:translateY(-2px);
 box-shadow:0 8px 26px #a56bff35!important
}
div[data-testid="stChatMessage"]{background:#0d0a12!important;border:1px solid #33243c!important;border-radius:18px!important;padding:1.05rem 1.2rem!important;margin:.7rem 0!important}
div[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p{color:#f1eaf4!important}
[data-testid="stProgressBar"]>div>div{background:linear-gradient(90deg,#ff3d9a,#a56bff)!important}


.emergency-page{background:radial-gradient(ellipse at 50% 0%,#64101a 0%,#25070c 52%,#080304 100%);border:1px solid #8b2935;border-radius:26px;padding:clamp(1.3rem,4vw,3.5rem);box-shadow:0 0 80px #d7193025}
.emergency-kicker{font:800 .75rem 'DM Mono',monospace;letter-spacing:2.6px;color:#ffadb4}
.emergency-title{font:900 clamp(2.8rem,8vw,6rem) Manrope,sans-serif;color:#fff;line-height:.98;letter-spacing:-2px;margin:1rem 0}
.emergency-copy{font-size:1.1rem;color:#ffe0e3;max-width:850px}
.call-card{background:linear-gradient(135deg,#a80d21,#ed263c);border:2px solid #ff7f8b;border-radius:24px;padding:clamp(1.5rem,4vw,3rem);text-align:center;box-shadow:0 0 55px #ff233b42;margin:1.5rem 0}
.call-label{font:800 .78rem 'DM Mono',monospace;letter-spacing:2.4px;color:#ffe1e4}
.call-number{font:900 clamp(4.5rem,13vw,8rem) Manrope,sans-serif;color:#fff;line-height:1.05;letter-spacing:-4px}
.call-sub{font-size:1rem;color:#ffe4e7}
.emergency-step{background:#240b10;border:1px solid #762832;border-radius:15px;padding:1rem 1.15rem;color:#fff}
.emergency-step b{color:#ff9aa4}
.emergency-map-card{background:#19090e;border:1px solid #6c2630;border-radius:20px;padding:1.2rem}
.emergency-page h2,.emergency-page h3{color:#fff!important}
.emergency-page p,.emergency-page label{color:#f7dadd!important}
.hospital-item{background:#160d12;border:1px solid #542630;border-radius:14px;padding:1rem;margin:.55rem 0}
.hospital-item a{color:#ff929d!important;font-weight:700}
.st-key-emergency_launch button{background:linear-gradient(100deg,#a90e22,#ef263c)!important;color:#fff!important;border:1px solid #ff7580!important;font-size:1.08rem!important;font-weight:900!important;min-height:60px!important;box-shadow:0 0 32px #ff243b35!important}
.st-key-emergency_launch button:hover{transform:translateY(-2px);box-shadow:0 0 38px #ff243b66!important}


.st-key-chat_shell{
  background:linear-gradient(145deg,#0b0910 0%,#100b16 100%)!important;
  border:1px solid #38243f!important;border-radius:22px!important;
  padding:clamp(14px,2vw,28px)!important;margin:1rem 0 1.5rem!important;
  max-height:72vh!important;overflow-y:auto!important;
  box-shadow:0 18px 55px #0009,0 0 32px #a56bff0c!important;
  scrollbar-color:#573b64 #0b0910;scrollbar-width:thin;
}
.st-key-chat_shell [data-testid="stChatMessage"]{max-width:100%!important}
.st-key-emergency_launch button,.st-key-emergency_launch [data-testid="stButton"] button,
div[class*="st-key-emergency_launch"] button{
  background:linear-gradient(100deg,#b50920 0%,#ed1c35 55%,#ff4353 100%)!important;
  color:#fff!important;border:1px solid #ff7884!important;border-radius:14px!important;
  min-height:64px!important;font-size:1.12rem!important;font-weight:900!important;
  letter-spacing:.6px!important;box-shadow:0 0 34px #f21d3938!important;
}
.st-key-emergency_launch button:hover,.st-key-emergency_launch [data-testid="stButton"] button:hover,
div[class*="st-key-emergency_launch"] button:hover{
  background:linear-gradient(100deg,#d20b27,#ff334b)!important;
  transform:translateY(-2px);box-shadow:0 0 42px #ff263f70!important;
}
.directory-heading{margin:.4rem 0 1rem}
.directory-kicker{font:700 .68rem 'DM Mono',monospace;letter-spacing:2px;color:#ff80bd}
.directory-heading h3{font:800 1.55rem Manrope,sans-serif;color:#fff;margin:.35rem 0}
.directory-heading p{color:#bdb2c5;font-size:.9rem}
.directory-map-link{display:block;text-align:center;padding:.8rem 1rem;border:1px solid #79456f;border-radius:12px;color:#ff9bcf!important;background:#1a1020;text-decoration:none;font-weight:800;margin:.6rem 0 1rem}
.directory-card{border:1px solid #35263e;background:linear-gradient(140deg,#100d15,#0a090e);border-radius:15px;padding:1rem 1.1rem;margin:.7rem 0;animation:fadeIn .3s ease both}
.directory-type{font:700 .62rem 'DM Mono',monospace;letter-spacing:1.6px;color:#b98aff;margin-bottom:.35rem}
.directory-name{font:800 1.04rem Manrope,sans-serif;color:#fff;margin-bottom:.25rem}
.directory-address{color:#c9c0d0;font-size:.84rem;line-height:1.45}
.directory-description{color:#95899d;font-size:.76rem;margin:.35rem 0 .65rem}
.directory-card a{color:#ff80bd!important;font-size:.74rem;font-weight:800;letter-spacing:.5px;text-decoration:none}


/* CAREPATH — completely remove Streamlit Deploy controls */
[data-testid="stDeployButton"],
div[data-testid="stDeployButton"],
.stDeployButton {
    display: none !important;
    visibility: hidden !important;
    opacity: 0 !important;
    pointer-events: none !important;
    width: 0 !important;
    height: 0 !important;
}

/* Hide the default Streamlit toolbar */
[data-testid="stToolbar"] {
    display: none !important;
}

/* Keep the header transparent */
[data-testid="stHeader"] {
    background: transparent !important;
}

</style>
""", unsafe_allow_html=True)


if "lang" not in st.session_state: st.session_state.lang = "English"
if "chat_step" not in st.session_state: st.session_state.chat_step = "welcome"
if "chat_answers" not in st.session_state: st.session_state.chat_answers = {}
if "chat_history" not in st.session_state: st.session_state.chat_history = []
if "result" not in st.session_state: st.session_state.result = None
if "emergency_mode" not in st.session_state: st.session_state.emergency_mode = False

# Language copy for the guided assistant.
LANGUAGE_NAMES = {"English":"English", "हिन्दी":"हिन्दी", "ಕನ್ನಡ":"ಕನ್ನಡ"}
SYMPTOM_OPTIONS = {
    "English": SYMPTOMS,
    "हिन्दी": SYMPTOM_HI,
    "ಕನ್ನಡ": SYMPTOM_KN
}
AGE_OPTIONS = {
    "English": ["Adult (18–64)", "Child (5–17)", "Young child (1–4)", "Infant (under 1)", "Older adult (65+)"],
    "हिन्दी": ["वयस्क (18–64)", "बच्चा (5–17)", "छोटा बच्चा (1–4)", "शिशु (1 वर्ष से कम)", "बुज़ुर्ग (65+)"],
    "ಕನ್ನಡ": ["ವಯಸ್ಕ (18–64)", "ಮಗು (5–17)", "ಚಿಕ್ಕ ಮಗು (1–4)", "ಶಿಶು (1 ವರ್ಷಕ್ಕಿಂತ ಕಡಿಮೆ)", "ಹಿರಿಯರು (65+)"]
}
AGE_MAP = {
    "वयस्क (18–64)":"Adult (18–64)", "बच्चा (5–17)":"Child (5–17)", "छोटा बच्चा (1–4)":"Young child (1–4)",
    "शिशु (1 वर्ष से कम)":"Infant (under 1)", "बुज़ुर्ग (65+)":"Older adult (65+)",
    "ವಯಸ್ಕ (18–64)":"Adult (18–64)", "ಮಗು (5–17)":"Child (5–17)", "ಚಿಕ್ಕ ಮಗು (1–4)":"Young child (1–4)",
    "ಶಿಶು (1 ವರ್ಷಕ್ಕಿಂತ ಕಡಿಮೆ)":"Infant (under 1)", "ಹಿರಿಯರು (65+)":"Older adult (65+)"
}
DURATION_OPTIONS = {
    "English":["Less than 24 hours","1–2 days","3–5 days","More than 5 days"],
    "हिन्दी":["24 घंटे से कम","1–2 दिन","3–5 दिन","5 दिन से अधिक"],
    "ಕನ್ನಡ":["24 ಗಂಟೆಗಳಿಗಿಂತ ಕಡಿಮೆ","1–2 ದಿನಗಳು","3–5 ದಿನಗಳು","5 ದಿನಗಳಿಗಿಂತ ಹೆಚ್ಚು"]
}
DURATION_MAP = {
    "24 घंटे से कम":"Less than 24 hours","1–2 दिन":"1–2 days","3–5 दिन":"3–5 days","5 दिन से अधिक":"More than 5 days",
    "24 ಗಂಟೆಗಳಿಗಿಂತ ಕಡಿಮೆ":"Less than 24 hours","1–2 ದಿನಗಳು":"1–2 days","3–5 ದಿನಗಳು":"3–5 days","5 ದಿನಗಳಿಗಿಂತ ಹೆಚ್ಚು":"More than 5 days"
}
RISK_OPTIONS = {
    "English":["Pregnancy","Diabetes","Heart disease","High blood pressure","Weakened immunity"],
    "हिन्दी":["गर्भावस्था","मधुमेह","हृदय रोग","उच्च रक्तचाप","कमज़ोर प्रतिरक्षा"],
    "ಕನ್ನಡ":["ಗರ್ಭಾವಸ್ಥೆ","ಮಧುಮೇಹ","ಹೃದಯ ಕಾಯಿಲೆ","ಅಧಿಕ ರಕ್ತದೊತ್ತಡ","ಕಡಿಮೆ ರೋಗನಿರೋಧಕ ಶಕ್ತಿ"]
}
RISK_MAP = {
    "गर्भावस्था":"Pregnancy","मधुमेह":"Diabetes","हृदय रोग":"Heart disease","उच्च रक्तचाप":"High blood pressure","कमज़ोर प्रतिरक्षा":"Weakened immunity",
    "ಗರ್ಭಾವಸ್ಥೆ":"Pregnancy","ಮಧುಮೇಹ":"Diabetes","ಹೃದಯ ಕಾಯಿಲೆ":"Heart disease","ಅಧಿಕ ರಕ್ತದೊತ್ತಡ":"High blood pressure","ಕಡಿಮೆ ರೋಗನಿರೋಧಕ ಶಕ್ತಿ":"Weakened immunity"
}
TEXT = {
"English":{
"lang_kicker":"CARE IN YOUR LANGUAGE","lang_title":"Choose how you'd like to chat",
"eyebrow":"E-13  /  HEALTHCARE INNOVATION","title":"Know where to go.\nKnow when to go.",
"subtitle":"A guided health conversation that helps you find the right level of care — without diagnosing.",
"pill":"SAFETY-FIRST  /  PRIVATE BY DESIGN  /  THREE LANGUAGES",
"disclaimer":"Educational prototype only. Not a medical device or a substitute for professional care. If someone may be in immediate danger, contact emergency services now.",
"welcome":"Hi. I'm the CarePath assistant. How may I help you today?",
"welcome_sub":"Choose an option to get started. You can go through this at your own pace.",
"start1":"Check my symptoms","start2":"Check symptoms for someone else","start3":"I’m not sure where to start",
"red_q":"Before we begin, are any of these emergency warning signs happening right now?",
"red_sub":"Select any that apply. If none apply, choose “None of these”. If you are unsure, tell me.",
"none":"None of these","unsure":"I'm not sure",
"sym_q":"What are you experiencing?","sym_sub":"Choose all that apply. You can select more than one.",
"duration_q":"How long have you been experiencing these symptoms?",
"severity_q":"How would you describe the severity right now?",
"mild":"Mild","moderate":"Moderate","severe":"Severe","worst":"Very severe",
"worse_q":"Are your symptoms getting worse?",
"yes":"Yes","no":"No","not_sure":"Not sure",
"age_q":"Who are we checking in for?",
"risk_q":"Do any of these health factors apply?",
"risk_sub":"Choose any that apply, or select none.",
"continue":"Continue","finish":"Get my care guidance","restart":"Start a new check",
"reason":"Why this guidance?","next":"What to do next","watch":"Warning signs to watch for",
"emergency":"A possible emergency warning sign was selected. Please seek emergency help now.",
"generic":"Your answers have been reviewed by CarePath's safety-first guidance engine.",
"progress":"CONVERSATION PROGRESS","step":"Step",
"privacy":"Your answers stay in this session and are not sent to an AI service. No account is required.",
"footer":"CAREPATH  /  STUDENT PROTOTYPE  /  NOT CLINICALLY VALIDATED",
"about":"How CarePath works","about_text":"CarePath first checks emergency warning signs. If one is selected, it bypasses the scoring engine and advises immediate emergency assessment. Otherwise, a transparent rule-based engine considers symptom severity, duration, age, risk factors and uncertainty. This is a student prototype, not a clinically validated triage system.",
"missing":"Please select at least one symptom to continue.",
},
"हिन्दी":{
"lang_kicker":"आपकी भाषा में स्वास्थ्य सहायता","lang_title":"आप किस भाषा में बात करना चाहेंगे?",
"eyebrow":"E-13  /  स्वास्थ्य नवाचार","title":"सही जगह जानें।\nसही समय जानें।",
"subtitle":"बिना बीमारी का निदान किए, सही चिकित्सा सहायता चुनने में मदद करने वाली बातचीत।",
"pill":"सुरक्षा पहले  /  निजी  /  तीन भाषाएँ",
"disclaimer":"यह केवल शैक्षणिक प्रोटोटाइप है। यह चिकित्सा सलाह का विकल्प नहीं है। तुरंत खतरा हो तो आपातकालीन सेवा से संपर्क करें।",
"welcome":"नमस्ते। मैं CarePath सहायक हूँ। आज मैं आपकी कैसे मदद कर सकता हूँ?",
"welcome_sub":"शुरू करने के लिए एक विकल्प चुनें।",
"start1":"अपने लक्षण जाँचें","start2":"किसी और के लक्षण जाँचें","start3":"समझ नहीं आ रहा कहाँ से शुरू करें",
"red_q":"शुरू करने से पहले, क्या इनमें से कोई आपातकालीन चेतावनी संकेत अभी मौजूद है?",
"red_sub":"लागू होने वाले सभी विकल्प चुनें। कोई नहीं है तो “इनमें से कोई नहीं” चुनें।",
"none":"इनमें से कोई नहीं","unsure":"मुझे पक्का नहीं है",
"sym_q":"आपको क्या परेशानी हो रही है?","sym_sub":"लागू होने वाले सभी विकल्प चुनें।",
"duration_q":"ये लक्षण कितने समय से हैं?","severity_q":"अभी लक्षण कितने गंभीर हैं?",
"mild":"हल्के","moderate":"मध्यम","severe":"गंभीर","worst":"बहुत गंभीर",
"worse_q":"क्या लक्षण बढ़ रहे हैं?","yes":"हाँ","no":"नहीं","not_sure":"पक्का नहीं",
"age_q":"यह जाँच किसके लिए है?","risk_q":"क्या इनमें से कोई स्वास्थ्य स्थिति लागू होती है?",
"risk_sub":"लागू विकल्प चुनें या कोई नहीं चुनें।",
"continue":"आगे बढ़ें","finish":"सहायता का सुझाव देखें","restart":"नई जाँच शुरू करें",
"reason":"यह सुझाव क्यों?","next":"अब क्या करें","watch":"इन चेतावनी संकेतों पर ध्यान दें",
"emergency":"संभावित आपातकालीन चेतावनी संकेत चुना गया है। कृपया तुरंत आपातकालीन सहायता लें।",
"generic":"CarePath के सुरक्षा-आधारित मार्गदर्शन इंजन ने आपके उत्तरों की समीक्षा की है।",
"progress":"बातचीत की प्रगति","step":"चरण",
"privacy":"आपके उत्तर इस सत्र में रहते हैं और किसी AI सेवा को नहीं भेजे जाते।",
"footer":"CAREPATH  /  छात्र प्रोटोटाइप  /  चिकित्सकीय रूप से सत्यापित नहीं",
"about":"CarePath कैसे काम करता है","about_text":"CarePath पहले आपातकालीन चेतावनी संकेतों की जाँच करता है। अन्यथा नियम-आधारित इंजन गंभीरता, अवधि, उम्र, जोखिम और अनिश्चितता देखता है। यह छात्र प्रोटोटाइप है, चिकित्सकीय रूप से सत्यापित प्रणाली नहीं।",
"missing":"आगे बढ़ने के लिए कम से कम एक लक्षण चुनें।","free_text_placeholder":"उदाहरण: कल से सिरदर्द है..."
},
"ಕನ್ನಡ":{
"lang_kicker":"ನಿಮ್ಮ ಭಾಷೆಯಲ್ಲಿ ಆರೋಗ್ಯ ಸಹಾಯ","lang_title":"ನೀವು ಯಾವ ಭಾಷೆಯಲ್ಲಿ ಮಾತನಾಡಲು ಬಯಸುತ್ತೀರಿ?",
"eyebrow":"E-13  /  ಆರೋಗ್ಯ ನವೀನತೆ","title":"ಎಲ್ಲಿ ಹೋಗಬೇಕು.\nಯಾವಾಗ ಹೋಗಬೇಕು.",
"subtitle":"ರೋಗನಿರ್ಣಯ ಮಾಡದೆ ಸರಿಯಾದ ಆರೈಕೆಯ ಮಟ್ಟವನ್ನು ಕಂಡುಕೊಳ್ಳಲು ಮಾರ್ಗದರ್ಶಿತ ಸಂಭಾಷಣೆ.",
"pill":"ಸುರಕ್ಷತೆ ಮೊದಲು  /  ಖಾಸಗಿ  /  ಮೂರು ಭಾಷೆಗಳು",
"disclaimer":"ಇದು ಶೈಕ್ಷಣಿಕ ಮಾದರಿ ಮಾತ್ರ. ವೈದ್ಯಕೀಯ ಸಲಹೆಗೆ ಪರ್ಯಾಯವಲ್ಲ. ತಕ್ಷಣದ ಅಪಾಯವಿದ್ದರೆ ತುರ್ತು ಸೇವೆಯನ್ನು ಸಂಪರ್ಕಿಸಿ.",
"welcome":"ನಮಸ್ಕಾರ. ನಾನು CarePath ಸಹಾಯಕ. ಇಂದು ನಿಮಗೆ ಹೇಗೆ ಸಹಾಯ ಮಾಡಲಿ?",
"welcome_sub":"ಪ್ರಾರಂಭಿಸಲು ಒಂದು ಆಯ್ಕೆಯನ್ನು ಆರಿಸಿ.",
"start1":"ನನ್ನ ಲಕ್ಷಣಗಳನ್ನು ಪರಿಶೀಲಿಸಿ","start2":"ಬೇರೊಬ್ಬರ ಲಕ್ಷಣಗಳನ್ನು ಪರಿಶೀಲಿಸಿ","start3":"ಎಲ್ಲಿಂದ ಪ್ರಾರಂಭಿಸಬೇಕು ತಿಳಿದಿಲ್ಲ",
"red_q":"ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು, ಈ ತುರ್ತು ಎಚ್ಚರಿಕೆ ಸೂಚನೆಗಳಲ್ಲಿ ಯಾವುದಾದರೂ ಈಗ ಇದೆಯೇ?",
"red_sub":"ಅನ್ವಯಿಸುವ ಎಲ್ಲವನ್ನೂ ಆಯ್ಕೆಮಾಡಿ. ಯಾವುದೂ ಇಲ್ಲದಿದ್ದರೆ “ಇವುಗಳಲ್ಲಿ ಯಾವುದೂ ಇಲ್ಲ” ಆಯ್ಕೆಮಾಡಿ.",
"none":"ಇವುಗಳಲ್ಲಿ ಯಾವುದೂ ಇಲ್ಲ","unsure":"ಖಚಿತವಿಲ್ಲ",
"sym_q":"ನಿಮಗೆ ಯಾವ ತೊಂದರೆಗಳಿವೆ?","sym_sub":"ಅನ್ವಯಿಸುವ ಎಲ್ಲವನ್ನೂ ಆಯ್ಕೆಮಾಡಿ.",
"duration_q":"ಈ ಲಕ್ಷಣಗಳು ಎಷ್ಟು ಸಮಯದಿಂದ ಇವೆ?","severity_q":"ಈಗ ಲಕ್ಷಣಗಳ ತೀವ್ರತೆ ಹೇಗಿದೆ?",
"mild":"ಕಡಿಮೆ","moderate":"ಮಧ್ಯಮ","severe":"ತೀವ್ರ","worst":"ಅತ್ಯಂತ ತೀವ್ರ",
"worse_q":"ಲಕ್ಷಣಗಳು ಹೆಚ್ಚಾಗುತ್ತಿವೆಯೇ?","yes":"ಹೌದು","no":"ಇಲ್ಲ","not_sure":"ಖಚಿತವಿಲ್ಲ",
"age_q":"ಯಾರಿಗಾಗಿ ಪರಿಶೀಲಿಸುತ್ತಿದ್ದೇವೆ?","risk_q":"ಈ ಆರೋಗ್ಯ ಅಂಶಗಳಲ್ಲಿ ಯಾವುದಾದರೂ ಅನ್ವಯಿಸುತ್ತದೆಯೇ?",
"risk_sub":"ಅನ್ವಯಿಸುವುದನ್ನು ಆಯ್ಕೆಮಾಡಿ ಅಥವಾ ಯಾವುದೂ ಇಲ್ಲ ಆಯ್ಕೆಮಾಡಿ.",
"continue":"ಮುಂದುವರಿಸಿ","finish":"ಆರೈಕೆ ಮಾರ್ಗದರ್ಶನ ಪಡೆಯಿರಿ","restart":"ಹೊಸ ಪರಿಶೀಲನೆ ಪ್ರಾರಂಭಿಸಿ",
"reason":"ಈ ಮಾರ್ಗದರ್ಶನ ಏಕೆ?","next":"ಮುಂದೆ ಏನು ಮಾಡಬೇಕು","watch":"ಈ ಎಚ್ಚರಿಕೆ ಸೂಚನೆಗಳನ್ನು ಗಮನಿಸಿ",
"emergency":"ಸಂಭಾವ್ಯ ತುರ್ತು ಎಚ್ಚರಿಕೆ ಸೂಚನೆಯನ್ನು ಆಯ್ಕೆಮಾಡಲಾಗಿದೆ. ದಯವಿಟ್ಟು ತಕ್ಷಣ ತುರ್ತು ಸಹಾಯ ಪಡೆಯಿರಿ.",
"generic":"CarePath ಸುರಕ್ಷತಾ ಮಾರ್ಗದರ್ಶನ ವ್ಯವಸ್ಥೆಯು ನಿಮ್ಮ ಉತ್ತರಗಳನ್ನು ಪರಿಶೀಲಿಸಿದೆ.",
"progress":"ಸಂಭಾಷಣೆಯ ಪ್ರಗತಿ","step":"ಹಂತ",
"privacy":"ನಿಮ್ಮ ಉತ್ತರಗಳು ಈ ಸೆಷನ್‌ನಲ್ಲೇ ಇರುತ್ತವೆ; ಯಾವುದೇ AI ಸೇವೆಗೆ ಕಳುಹಿಸಲಾಗುವುದಿಲ್ಲ.",
"footer":"CAREPATH  /  ವಿದ್ಯಾರ್ಥಿ ಮಾದರಿ  /  ವೈದ್ಯಕೀಯವಾಗಿ ದೃಢೀಕರಿಸಿಲ್ಲ",
"about":"CarePath ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ","about_text":"CarePath ಮೊದಲು ತುರ್ತು ಎಚ್ಚರಿಕೆ ಸೂಚನೆಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. ನಂತರ ನಿಯಮಾಧಾರಿತ ವ್ಯವಸ್ಥೆಯು ತೀವ್ರತೆ, ಅವಧಿ, ವಯಸ್ಸು, ಅಪಾಯದ ಅಂಶಗಳು ಮತ್ತು ಅನಿಶ್ಚಿತತೆಯನ್ನು ಪರಿಗಣಿಸುತ್ತದೆ. ಇದು ವೈದ್ಯಕೀಯವಾಗಿ ದೃಢೀಕರಿಸದ ವಿದ್ಯಾರ್ಥಿ ಮಾದರಿ.",
"missing":"ಮುಂದುವರಿಸಲು ಕನಿಷ್ಠ ಒಂದು ಲಕ್ಷಣವನ್ನು ಆಯ್ಕೆಮಾಡಿ.","free_text_placeholder":"ಉದಾಹರಣೆ: ನಿನ್ನೆಂದಿನಿಂದ ತಲೆನೋವು ಇದೆ..."
}
}


# Language selector state is intentionally independent of the clinical conversation.
st.markdown("""
<div class="brandbar">
  <div class="brandname"><span>+</span> CAREPATH</div>
  <div class="brandmeta">SYMPTOM TRIAGE ASSISTANT &nbsp; / &nbsp; E-13</div>
</div>
""", unsafe_allow_html=True)
st.markdown("""<div class="language-wrap"><div class="language-kicker">CARE IN YOUR LANGUAGE</div><div class="language-title">Choose how you'd like to chat</div></div>""", unsafe_allow_html=True)
lcols = st.columns([1,1,1,1,1])
langs = ["English","हिन्दी","ಕನ್ನಡ"]
for i, language in enumerate(langs):
    with lcols[i+1]:
        if st.button(language, key=f"lang_{i}", type="primary" if st.session_state.lang == language else "secondary", use_container_width=True):
            st.session_state.lang = language
            st.rerun()
t = TEXT[st.session_state.lang]

if st.session_state.emergency_mode:
    st.markdown("""
    <div class="emergency-page">
      <div class="emergency-kicker">CAREPATH / EMERGENCY RESPONSE</div>
      <div class="emergency-title">GET HELP.<br>RIGHT NOW.</div>
      <p class="emergency-copy">If someone may be in immediate danger, call emergency services now. Do not wait for this app to assess the situation.</p>
      <div class="call-card">
        <div class="call-label">INDIA · NATIONAL EMERGENCY NUMBER</div>
        <div class="call-number">112</div>
        <div class="call-sub">Use the button below on a phone that supports calling links.</div>
        <a href="tel:112" style="display:inline-block;background:#fff;color:#a80e20;padding:15px 34px;border-radius:12px;font-weight:900;font-size:1.2rem;text-decoration:none;margin-top:12px">CALL 112 NOW</a>
      </div>
      <h2>WHAT TO DO</h2>
      <div class="emergency-step"><b>01 / CALL</b><br>Call 112 and clearly state that you need emergency assistance.</div><br>
      <div class="emergency-step"><b>02 / SHARE YOUR LOCATION</b><br>Tell the operator your area, street, nearby landmark or building name.</div><br>
      <div class="emergency-step"><b>03 / FOLLOW INSTRUCTIONS</b><br>Follow the emergency operator's directions.</div><br>
      <div class="emergency-step"><b>04 / GET HELP NEARBY</b><br>Ask someone nearby to assist while emergency services are contacted.</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("## NEARBY HOSPITALS")
    st.error("Call 112 first. Hospital search is secondary and must never delay emergency assistance.")
    render_hospital_finder("emergency", emergency=True)
    if st.button("Return to CarePath home", key="leave_emergency", use_container_width=True):
        st.session_state.emergency_mode = False
        st.rerun()
else:
    with st.container(key="emergency_launch"):
        if st.button("EMERGENCY  ·  GET HELP NOW", key="open_emergency", use_container_width=True, type="primary"):
            st.session_state.emergency_mode = True
            st.rerun()

    st.markdown(f"""<div class="hero">
    <div class="eyebrow">{t['eyebrow']}</div>
    <h1>{t['title']}</h1>
    <p>{t['subtitle']}</p>
    <span class="pill">{t['pill']}</span>
    </div>""", unsafe_allow_html=True)
    st.markdown(f'<div class="notice">{t["disclaimer"]}</div>', unsafe_allow_html=True)


    with st.expander("Find hospitals and clinics by locality", expanded=False):
        render_hospital_finder("regular", emergency=False)

    # Lightweight app navigation.
    nav1, nav2 = st.tabs(["CarePath assistant", t["about"]])
    with nav2:
        st.markdown(f"### {t['about']}")
        st.write(t["about_text"])
        st.info("CarePath does not diagnose conditions or recommend medicines. For immediate danger, contact emergency services.")

    with nav1:
        with st.container(key="chat_shell"):
            # Render conversation transcript.
            total_steps = 7
            step_order = ["welcome","red_flags","symptoms","duration","severity","worsening","age","risk","result"]
            current_idx = step_order.index(st.session_state.chat_step) if st.session_state.chat_step in step_order else 0
            st.progress(min(current_idx / (len(step_order)-1), 1.0), text=f"{t['progress']}  ·  {min(current_idx+1,len(step_order))} / {len(step_order)}")

            if len(st.session_state.chat_history) > 4:
                with st.expander("View earlier conversation"):
                    for msg in st.session_state.chat_history[:-4]:
                        with st.chat_message(msg["role"]):
                            st.markdown(msg["content"])
            for msg in st.session_state.chat_history[-4:]:
                with st.chat_message(msg["role"]):
                    st.markdown(msg["content"])

            def record_user(value):
                st.session_state.chat_history.append({"role":"user","content":str(value)})

            def record_assistant(value):
                st.session_state.chat_history.append({"role":"assistant","content":str(value)})

            def go(step):
                st.session_state.chat_step = step
                st.rerun()

            def add_answer(current_prompt, display_value, key, next_step, stored_value=None):
                record_assistant(current_prompt)
                record_user(display_value)
                st.session_state.chat_answers[key] = display_value if stored_value is None else stored_value
                go(next_step)

            def make_payload():
                a = st.session_state.chat_answers
                return {
                    "symptoms": a.get("symptoms", []),
                                    "duration": a.get("duration", "Less than 24 hours"),
                    "severity": a.get("severity", 4),
                    "age": a.get("age", "Adult (18–64)"),
                    "risk": a.get("risk", []),
                    "worsening": a.get("worsening", "No"),
                    "uncertain": a.get("uncertain", False),
                    "red_flags": a.get("red_flags", []),
                    "red_flag_yes": a.get("red_flag_yes", False)
                }

            step = st.session_state.chat_step
            if step == "welcome":
                with st.chat_message("assistant"):
                    st.markdown(f"**{t['welcome']}**  \n{t['welcome_sub']}")
                a,b,c = st.columns(3)
                for col, label, value in [(a,t["start1"],"myself"),(b,t["start2"],"someone else"),(c,t["start3"],"unsure")]:
                    with col:
                        if st.button(label, key=f"welcome_{value}", use_container_width=True, type="primary" if value=="myself" else "secondary"):
                            record_assistant(t["welcome"])
                            record_user(label)
                            st.session_state.chat_answers["who"] = value
                            go("red_flags")

            elif step == "red_flags":
                with st.chat_message("assistant"):
                    st.markdown(f"**{t['red_q']}**  \n{t['red_sub']}")
                red_labels = [RED_FLAG_LABELS[k][st.session_state.lang] for k in RED_KEYS]
                red_choices = red_labels + [t["none"], t["not_sure"]]
                selected_red_labels = st.multiselect(
                    "Emergency warning signs", red_choices, key="chat_red_flags",
                    label_visibility="collapsed", placeholder="Choose any that apply"
                )
                if st.button(t["continue"], key="red_continue", type="primary", use_container_width=True):
                    selected_keys = [RED_KEYS[red_labels.index(x)] for x in selected_red_labels if x in red_labels]
                    if selected_keys:
                        st.session_state.chat_answers["red_flags"] = selected_keys
                        st.session_state.chat_answers["red_flag_yes"] = True
                        record_assistant(t["red_q"])
                        record_user(", ".join(selected_red_labels))
                        st.session_state.result = assess(make_payload())
                        st.session_state.emergency_mode = True
                        st.rerun()
                    else:
                        st.session_state.chat_answers["red_flags"] = []
                        st.session_state.chat_answers["uncertain"] = t["not_sure"] in selected_red_labels
                        record_assistant(t["red_q"])
                        answer = ", ".join(selected_red_labels) if selected_red_labels else t["none"]
                        record_user(answer)
                        go("symptoms")

            elif step == "symptoms":
                with st.chat_message("assistant"):
                    st.markdown(f"**{t['sym_q']}**  \n{t['sym_sub']}")
                symptom_labels = SYMPTOM_OPTIONS[st.session_state.lang]
                selected_symptom_labels = st.multiselect(
                    "Symptoms", symptom_labels, key="chat_symptoms",
                    label_visibility="collapsed", placeholder="Choose one or more symptoms"
                )
                if st.button(t["continue"], key="sym_continue", type="primary", use_container_width=True):
                    if not selected_symptom_labels:
                        st.warning(t["missing"])
                    else:
                        selected = [SYMPTOMS[symptom_labels.index(x)] for x in selected_symptom_labels]
                        st.session_state.chat_answers["symptoms"] = selected
                        st.session_state.chat_answers.pop("free_text", None)
                        record_assistant(t["sym_q"])
                        record_user(", ".join(selected_symptom_labels))
                        go("duration")

            elif step == "duration":
                with st.chat_message("assistant"):
                    st.markdown(f"**{t['duration_q']}**")
                options = DURATION_OPTIONS[st.session_state.lang]
                cols = st.columns(2)
                for i, option in enumerate(options):
                    with cols[i%2]:
                        if st.button(option, key=f"duration_{i}", use_container_width=True):
                            canonical = DURATION_MAP.get(option, option)
                            add_answer(t["duration_q"], canonical, "duration", "severity")

            elif step == "severity":
                with st.chat_message("assistant"):
                    st.markdown(f"**{t['severity_q']}**")
                labels = [t["mild"],t["moderate"],t["severe"],t["worst"]]
                scores = [2,5,8,10]
                cols = st.columns(4)
                for i,(col,label,score) in enumerate(zip(cols,labels,scores)):
                    with col:
                        if st.button(label, key=f"severity_{i}", use_container_width=True):
                            add_answer(t["severity_q"], label, "severity", "worsening", score)

            elif step == "worsening":
                with st.chat_message("assistant"):
                    st.markdown(f"**{t['worse_q']}**")
                cols = st.columns(3)
                for i,(col,label,value) in enumerate(zip(cols,[t["yes"],t["no"],t["not_sure"]],["Yes","No","Not sure"])):
                    with col:
                        if st.button(label, key=f"worse_{i}", use_container_width=True):
                            add_answer(t["worse_q"], label, "worsening", "age")

            elif step == "age":
                with st.chat_message("assistant"):
                    st.markdown(f"**{t['age_q']}**")
                options = AGE_OPTIONS[st.session_state.lang]
                cols = st.columns(2)
                for i,option in enumerate(options):
                    with cols[i%2]:
                        if st.button(option, key=f"age_{i}", use_container_width=True):
                            canonical = AGE_MAP.get(option, option)
                            add_answer(t["age_q"], option, "age", "risk", canonical)

            elif step == "risk":
                with st.chat_message("assistant"):
                    st.markdown(f"**{t['risk_q']}**  \n{t['risk_sub']}")
                options = RISK_OPTIONS[st.session_state.lang]
                risk_choices = options + [t["none"]]
                selected_risk = st.multiselect(
                    "Health factors", risk_choices, key="chat_risk",
                    label_visibility="collapsed", placeholder="Choose any that apply"
                )
                if st.button(t["finish"], key="risk_finish", type="primary", use_container_width=True):
                    canonical = [] if t["none"] in selected_risk else [RISK_MAP.get(x,x) for x in selected_risk]
                    st.session_state.chat_answers["risk"] = canonical
                    record_assistant(t["risk_q"])
                    record_user(t["none"] if t["none"] in selected_risk or not selected_risk else ", ".join(selected_risk))
                    st.session_state.result = assess(make_payload())
                    go("result")

            elif step == "result":
                result = st.session_state.result or assess(make_payload())
                display = translate_result(result, st.session_state.lang)
                palette = {"Emergency":"#ff5578","Hospital":"#ffad62","Clinic":"#a56bff","Self-care":"#58d6a3"}
                color = palette[result["level"]]
                with st.chat_message("assistant"):
                    st.markdown(f"### {t['result'] if 'result' in t else 'Your care guidance'}")
                    st.markdown(f"<div class='result' style='border-top:5px solid {color}'><div class='smallcap'>CAREPATH GUIDANCE</div><h2 style='color:{color}'>{display['level']}</h2><p>{display['summary']}</p></div>", unsafe_allow_html=True)
                    st.markdown(f"**{t['reason']}**")
                    st.write(display["reason"])
                    st.markdown(f"**{t['next']}**")
                    for item in display["next_steps"]:
                        st.markdown(f"- {item}")
                    st.markdown(f"**{t['watch']}**")
                    st.write(display["warning"])
                if result["level"] == "Emergency":
                    st.error("Call 112 or 108 now. Do not delay emergency care to continue using this prototype.")
                else:
                    st.info("If symptoms worsen or you feel unsafe, seek urgent medical help.")
                st.caption("This is an educational prototype with illustrative, unvalidated rules. It is not a clinical triage decision.")
                if result["level"] == "Clinic":
                    st.markdown("### Find a clinic in your locality")
                    if "result_directory_locality" not in st.session_state:
                        st.session_state["result_directory_locality"] = st.session_state.get("regular_directory_locality", "Choose a locality")
                    render_hospital_finder("result", force_type="Clinics")
                elif result["level"] == "Hospital":
                    st.markdown("### Find a hospital in your locality")
                    if "result_directory_locality" not in st.session_state:
                        st.session_state["result_directory_locality"] = st.session_state.get("regular_directory_locality", "Choose a locality")
                    render_hospital_finder("result", force_type="Hospitals")
                if st.button(t["restart"], key="restart_chat", type="primary", use_container_width=True):
                    for key in ["chat_step","chat_answers","chat_history","result"]:
                        st.session_state.pop(key, None)
                    st.rerun()

    st.markdown("---")
    st.caption(t["privacy"])
    st.markdown(f"<div style='text-align:center;color:#8f8498;font-size:.68rem;letter-spacing:1.4px;padding:1.2rem'>{t['footer']}</div>", unsafe_allow_html=True)
