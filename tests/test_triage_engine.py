from triage_engine import assess, detect_text_red_flags

def base(**kwargs):
    data = {
        "symptoms": ["Fever"], "free_text": "", "duration": "Less than 24 hours",
        "severity": 2, "age": "Adult (18–64)", "risk": [],
        "worsening": "No", "uncertain": False, "red_flags": []
    }
    data.update(kwargs)
    return data

def test_red_flag_overrides_low_score():
    result = assess(base(red_flags=["chest_pain"], severity=1))
    assert result["level"] == "Emergency"
    assert result["score"] is None

def test_red_flag_detected_in_free_text():
    assert "chest_pain" in detect_text_red_flags("I have chest pain and pressure")
    assert assess(base(free_text="I have chest pain")).get("level") == "Emergency"

def test_mild_case_self_care():
    assert assess(base())["level"] == "Self-care"

def test_worsening_escalates():
    result = assess(base(severity=5, duration="3–5 days", worsening="Yes"))
    assert result["level"] in ("Clinic", "Hospital")

def test_multiple_risk_factors_escalate():
    result = assess(base(severity=8, risk=["Diabetes", "Heart disease", "Pregnancy"], duration="More than 5 days"))
    assert result["level"] == "Hospital"

def test_uncertainty_adds_caution():
    normal = assess(base(severity=4))
    uncertain = assess(base(severity=4, uncertain=True))
    assert uncertain["score"] > normal["score"]
