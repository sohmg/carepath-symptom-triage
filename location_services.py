from urllib.parse import quote_plus
import streamlit as st

# Curated, hardcoded Bengaluru directory. No GPS, geocoding, or live location tracking.
# Listings and addresses should be rechecked with the facility before a visit.
DIRECTORY = {
    "Whitefield": {
        "hospitals": [
            ("Manipal Hospitals Whitefield", "ITPL Main Road, opposite Prestige Shantiniketan, Whitefield, Bengaluru 560066", "Multi-speciality hospital"),
            ("Aster Whitefield Hospital", "Sadaramangala, opposite ITPL Main Road, Whitefield, Bengaluru 560048", "Multi-speciality hospital"),
            ("Vydehi Institute of Medical Sciences & Research Centre", "82, Nallurahalli Main Road, Whitefield, Bengaluru 560066", "Teaching and multi-speciality hospital"),
            ("Medicover Hospitals Whitefield", "351, ITPL Main Road, Hoodi, Whitefield, Bengaluru 560048", "Multi-speciality hospital"),
        ],
        "clinics": [
            ("RxDx Clinics Whitefield", "7G, Council Khata 180/63, Kundalahalli Main Road, Whitefield, Bengaluru 560048", "Multi-speciality clinic"),
            ("Aster Clinic Whitefield", "Whitefield, Bengaluru", "Outpatient clinic; confirm exact branch and services before visiting"),
        ],
    },
    "Yelahanka": {
        "hospitals": [
            ("Manipal Hospital Yelahanka", "Sy No. 23/3, next to Brigade Honda, Venkatala Village, Yelahanka, Bengaluru 560064", "Multi-speciality hospital"),
            ("SPARSH Hospital Yelahanka", "International Airport Road, Kogilu Cross, Yelahanka, Bengaluru 560064", "Multi-speciality hospital"),
            ("Cytecare Hospitals", "Venkatala, near Bagalur Cross, Yelahanka, Bengaluru 560064", "Multi-speciality hospital with oncology focus"),
        ],
        "clinics": [
            ("Aster Clinic Yelahanka", "CRM Plaza, 1st A Main Road, Sector A, Yelahanka Satellite Town, Bengaluru 560064", "Multi-speciality outpatient clinic"),
            ("Samiksha Heart and Diabetic Care", "1226, 8th B Cross Road, Yelahanka Satellite Town, Bengaluru 560064", "Cardiology and general medicine clinic"),
            ("Ganga ENT Clinic", "30, 1st Main Road, Bagalur Cross, Anandnagar, Yelahanka, Bengaluru 560064", "ENT clinic"),
        ],
    },
    "Indiranagar": {
        "hospitals": [
            ("Chinmaya Mission Hospital", "Chinmaya Mission Hospital Road, Defence Colony, Indiranagar, Bengaluru 560038", "Multi-speciality hospital"),
            ("Revive Hospitals", "190, Paramahansa Yogananda Road, Hoysala Nagar, Indiranagar, Bengaluru 560038", "Multi-speciality hospital"),
            ("Sir C. V. Raman General Hospital", "80 Feet Road, Indiranagar, Bengaluru 560038", "Government general hospital"),
            ("Motherhood Hospital Indiranagar", "324, Chinmaya Mission Hospital Road, Indiranagar, Bengaluru 560038", "Women and children's hospital"),
        ],
        "clinics": [
            ("Apollo Clinic Indiranagar", "1st Floor, Plot 2012, 100 Feet Road, HAL 2nd Stage, Indiranagar, Bengaluru 560008", "Multi-speciality outpatient clinic"),
            ("Manipal Clinic Indiranagar", "352, Chinmaya Mission Hospital Road, Hoysala Nagar, Indiranagar, Bengaluru 560038", "Multi-speciality outpatient clinic"),
        ],
    },
    "Jayanagar": {
        "hospitals": [
            ("Apollo Speciality Hospital Jayanagar", "212, 14th Cross Road, near Madhavan Park Circle, Jayanagar, Bengaluru 560011", "Multi-speciality hospital"),
            ("Sagar Hospitals Jayanagar", "44/54, 30th Cross Road, 4th T Block East, Jayanagar, Bengaluru 560041", "Multi-speciality hospital"),
            ("General Hospital Jayanagar", "4th T Block, Jayanagar, Bengaluru", "Government general hospital"),
            ("Jayadeva Institute of Cardiovascular Sciences", "Bannerghatta Road, Jayanagar 9th Block, Bengaluru 560069", "Specialist cardiac institute"),
        ],
        "clinics": [
            ("Narayana Clinic Jayanagar", "1st Floor, Uday House, 1074, 8th B Main Road, Jayanagar 4th Block, Bengaluru 560011", "Multi-speciality outpatient clinic"),
            ("Manipal Clinic Jayanagar", "Jayanagar, Bengaluru", "Outpatient clinic; confirm exact branch and services before visiting"),
        ],
    },
    "Yeshwanthpur": {
        "hospitals": [
            ("Manipal Hospital Yeshwanthpur", "Brigade Gateway, 26/4, beside Metro, Yeshwanthpur, Bengaluru 560055", "Multi-speciality hospital"),
            ("SPARSH Hospital Yeshwanthpur", "4/1, Tumkur Road, Yeshwanthpur Industrial Area, Bengaluru 560022", "Multi-speciality hospital"),
            ("Fortis Hospital Yeshwanthpur", "2, Tumkur Road, next to Goraguntepalya Metro Station, Bengaluru 560022", "Multi-speciality hospital"),
        ],
        "clinics": [
            ("Tru Care Multi Speciality Clinic", "BK Nagar 1st Cross, Yeshwanthpur, Bengaluru", "Multi-speciality clinic; confirm current contact and timings"),
            ("Vijaya Keshava Clinic", "1, Yeshwanthpur Industrial Area, Phase 1, Bengaluru 560022", "General clinic; confirm current contact and timings"),
            ("Anaa My Health Nutricare", "Grand Club House, Golden Grand Club, Pipeline Road, Yeshwanthpur, Bengaluru", "Nutrition and diet consultation clinic"),
        ],
    },
    "Electronic City": {
        "hospitals": [
            ("Kauvery Hospital Electronic City", "92, Hewlett Packard Avenue, Konappana Agrahara, Electronic City, Bengaluru 560100", "Multi-speciality hospital"),
            ("KIMS Hospitals Electronic City", "Survey No. 37 & 38, PES University EC Campus, Hosur Road, Electronic City, Bengaluru 560100", "Multi-speciality hospital"),
            ("Manipal Hospital Electronic City", "Neeladri Road, Electronics City Phase 3, Doddathoguru, Bengaluru 560100", "Multi-speciality hospital"),
        ],
        "clinics": [
            ("Narayana Clinic Electronic City", "Neeladri Nagar, Electronic City Phase 1, Doddathoguru, Bengaluru 560100", "Multi-speciality outpatient clinic"),
            ("Apollo Clinic Electronic City", "323/100, opposite Ajmera Infinity, Neeladri Nagar, Electronic City Phase 1, Bengaluru 560100", "Multi-speciality outpatient clinic"),
        ],
    },
}

LOCALITIES = ["Choose a locality"] + list(DIRECTORY.keys())


def _maps_search(name, address):
    return "https://www.google.com/maps/search/?api=1&query=" + quote_plus(f"{name}, {address}, Bengaluru")


def render_hospital_finder(prefix="regular", emergency=False, force_type=None):
    """Render an offline-curated locality picker and preloaded hospital/clinic directory."""
    st.markdown(
        "<div class='directory-heading'><div class='directory-kicker'>BENGALURU CARE DIRECTORY</div>"
        "<h3>Find care close to you</h3>"
        "<p>Choose your locality. No GPS permission, live tracking or address entry is needed.</p></div>",
        unsafe_allow_html=True,
    )

    selected_locality = st.selectbox(
        "Choose your locality",
        LOCALITIES,
        key=f"{prefix}_directory_locality",
        label_visibility="visible",
    )

    if selected_locality == "Choose a locality":
        st.info("Choose one of the six supported localities to view its preloaded directory.")
        return

    if force_type:
        selected_type = force_type
        st.caption(f"Showing {selected_type.lower()} options for {selected_locality}.")
    elif emergency:
        selected_type = "Hospitals"
    else:
        selected_type = st.radio(
            "What are you looking for?",
            ["Hospitals", "Clinics"],
            horizontal=True,
            key=f"{prefix}_directory_type",
            label_visibility="visible",
        )

    category_key = "clinics" if selected_type == "Clinics" else "hospitals"
    places = DIRECTORY[selected_locality][category_key]

    map_url = "https://www.google.com/maps/search/?api=1&query=" + quote_plus(
        f"{selected_type} in {selected_locality}, Bengaluru"
    )
    st.markdown(
        f"<a class='directory-map-link' href='{map_url}' target='_blank' rel='noopener'>"
        f"Open {selected_locality} {selected_type.lower()} map in Google Maps</a>",
        unsafe_allow_html=True,
    )

    for name, address, description in places:
        url = _maps_search(name, address)
        st.markdown(
            f"<div class='directory-card'>"
            f"<div class='directory-type'>{selected_type[:-1].upper() if selected_type.endswith('s') else selected_type.upper()}</div>"
            f"<div class='directory-name'>{name}</div>"
            f"<div class='directory-address'>{address}</div>"
            f"<div class='directory-description'>{description}</div>"
            f"<a href='{url}' target='_blank' rel='noopener'>VIEW LOCATION & DIRECTIONS ↗</a>"
            f"</div>",
            unsafe_allow_html=True,
        )

    st.caption(
        "Curated demonstration directory. Listings, branch details, services and availability can change. "
        "Confirm directly with the facility before travelling. This directory is not a referral or endorsement."
    )
