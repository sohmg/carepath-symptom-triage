# CarePath — Symptom Triage Assistant (E-13)

A Streamlit prototype based on the H3 Healthcare problem statement: a multilingual assistant that guides users toward a level of care **without diagnosing**.

## Features
- English, Hindi and Kannada interface with prominent language switching
- Option-only chatbot flow with one question at a time, compact recent-turn history, and quick replies
- Dedicated red emergency mode with a prominent 112 call action; red-flag selections route directly to emergency mode
- Hardcoded Bengaluru hospital and clinic directory for Whitefield, Yelahanka, Indiranagar, Jayanagar, Yeshwanthpur and Electronic City
- Locality and care-type pickers; no GPS, live geocoding, location permissions or runtime directory API
- Emergency red-flag screening that bypasses scoring
- Deterministic weighted urgency scoring for Hospital, Clinic and Self-care
- Conservative handling of uncertainty
- India emergency information: 112 and 108
- No login, no personal identifiers, no database and no persistent storage
- Responsive Streamlit interface

## Run locally (macOS / Windows / Linux)

```bash
# 1. Open this project folder in VS Code / Terminal
python3 -m venv .venv

# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
# .venv\Scripts\Activate.ps1

pip install -r requirements.txt
streamlit run app.py
```

Streamlit will print a local URL (usually http://localhost:8501).

## Demo scenarios
1. **Emergency override:** select “Chest pain, pressure or tightness”. The app immediately returns Emergency; the score is bypassed.
2. **Hospital:** choose severe symptoms, duration over five days, older adult and multiple risk conditions.
3. **Clinic:** choose moderate severity and symptoms lasting 3–5 days.
4. **Self-care:** choose mild severity, less than 24 hours, adult, no risk factors and no worsening.
5. **Language:** change the language selector to हिन्दी or ಕನ್ನಡ and run the same guided flow.
6. **Out-of-scope medicine request:** the app does not provide medication or dosage advice; it only provides care-level guidance.

## Architecture
- `app.py`: Streamlit user interface and multilingual copy
- `triage_engine.py`: red-flag detector, deterministic scoring, care-level mapping and fixed-language result templates
- `location_services.py`: hardcoded locality directory and Google Maps search links
- `pages/1_Emergency.py`: isolated emergency interface
- `tests/test_triage_engine.py`: automated logic tests

## Safety and academic limitations
This is an educational student prototype. The rules and thresholds are illustrative and **have not been clinically validated**. It must not be used to make real medical decisions or delay care. A real deployment requires review by licensed clinicians, validated protocols, usability testing and privacy/security review.

The current build uses a deterministic rules engine and option pickers as an offline-first fallback. The curated directory is static; Google Maps links open externally for directions. It does not claim to have a live LLM integration. The architecture is intentionally separated so an LLM can later be added for symptom extraction and natural-language phrasing, while emergency rules remain deterministic and take precedence.

## Suggested next upgrades
- Add an LLM adapter that extracts a strict JSON schema from free-text input; never let it make the final urgency decision.
- Add clinician-reviewed red-flag rules and validated thresholds.
- Add voice input and more Indian languages.
- Add a clinician-consented visit summary.
