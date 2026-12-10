import streamlit as st
from location_services import render_hospital_finder

st.set_page_config(
    page_title="CarePath | Emergency",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@700;800;900&display=swap');
.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"]{background:#080304!important;color:#fff!important}
[data-testid="stHeader"]{background:#080304!important}
.block-container{max-width:1180px!important;padding:1.2rem clamp(14px,3vw,48px) 3rem!important}
#MainMenu,footer{visibility:hidden}
.emergency-page{background:radial-gradient(ellipse at 50% 0%,#64101a 0%,#25070c 52%,#080304 100%);border:1px solid #8b2935;border-radius:26px;padding:clamp(1.3rem,4vw,3.5rem);box-shadow:0 0 80px #d7193025}
.kicker{font:800 .75rem 'DM Mono',monospace;letter-spacing:2.6px;color:#ffadb4}
.big-title{font:900 clamp(2.8rem,8vw,6rem) Manrope,sans-serif;color:#fff;line-height:.98;letter-spacing:-2px;margin:1rem 0}
.copy{font-size:1.1rem;color:#ffe0e3;max-width:850px}
.call-card{background:linear-gradient(135deg,#a80d21,#ed263c);border:2px solid #ff7f8b;border-radius:24px;padding:clamp(1.5rem,4vw,3rem);text-align:center;box-shadow:0 0 55px #ff233b42;margin:1.5rem 0}
.call-label{font:800 .78rem 'DM Mono',monospace;letter-spacing:2.4px;color:#ffe1e4}
.call-number{font:900 clamp(4.5rem,13vw,8rem) Manrope,sans-serif;color:#fff;line-height:1.05;letter-spacing:-4px}
.call-sub{font-size:1rem;color:#ffe4e7}
.emergency-step{background:#240b10;border:1px solid #762832;border-radius:15px;padding:1rem 1.15rem;color:#fff}
.emergency-step b{color:#ff9aa4}
.emergency-map-card{background:#19090e;border:1px solid #6c2630;border-radius:20px;padding:1.2rem}
.emergency-map-card h2,.emergency-page h2{color:#fff!important}
.emergency-map-card p,.emergency-page p{color:#f7dadd!important}
.hospital-item{background:#160d12;border:1px solid #542630;border-radius:14px;padding:1rem;margin:.55rem 0}
.hospital-item a{color:#ff929d!important;font-weight:700}
div.stButton>button{background:#220b10!important;color:#ffe8eb!important;border:1px solid #85313b!important;border-radius:12px!important;min-height:48px;font-weight:800}
div.stButton>button:hover{background:#3b1018!important;border-color:#ff6575!important}
 .directory-heading{margin:.4rem 0 1rem}
.directory-kicker{font:700 .68rem 'DM Mono',monospace;letter-spacing:2px;color:#ff9da5}
.directory-heading h3{font:800 1.55rem Manrope,sans-serif;color:#fff;margin:.35rem 0}
.directory-heading p{color:#f0cbd0;font-size:.9rem}
.directory-map-link{display:block;text-align:center;padding:.8rem 1rem;border:1px solid #a23a49;border-radius:12px;color:#ffb0b8!important;background:#350d15;text-decoration:none;font-weight:800;margin:.6rem 0 1rem}
.directory-card{border:1px solid #71303b;background:#1a090e;border-radius:15px;padding:1rem 1.1rem;margin:.7rem 0}
.directory-type{font:700 .62rem 'DM Mono',monospace;letter-spacing:1.6px;color:#ff929e;margin-bottom:.35rem}
.directory-name{font:800 1.04rem Manrope,sans-serif;color:#fff;margin-bottom:.25rem}
.directory-address{color:#f1d8dc;font-size:.84rem;line-height:1.45}
.directory-description{color:#d5aeb4;font-size:.76rem;margin:.35rem 0 .65rem}
.directory-card a{color:#ff9ba5!important;font-size:.74rem;font-weight:800;letter-spacing:.5px;text-decoration:none}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="emergency-page">
  <div class="kicker">CAREPATH / EMERGENCY RESPONSE</div>
  <div class="big-title">GET HELP.<br>RIGHT NOW.</div>
  <p class="copy">If someone may be in immediate danger, call emergency services now. Do not wait for this app to assess the situation.</p>
  <div class="call-card">
    <div class="call-label">INDIA · NATIONAL EMERGENCY NUMBER</div>
    <div class="call-number">112</div>
    <div class="call-sub">Tap below to call from a phone that supports calling links.</div>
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
render_hospital_finder("emergency", emergency=True, force_type="Hospitals")
if st.button("RETURN TO CAREPATH HOME", use_container_width=True):
    st.switch_page("app.py")
