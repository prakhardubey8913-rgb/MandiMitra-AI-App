import streamlit as st
from datetime import date

st.set_page_config(page_title="MandiMitra AI", page_icon="🌾", layout="wide")

st.title("🌾 MandiMitra AI")
st.caption("A simple farming companion for crop planning and mandi price notes.")

st.info(
    "Demo version: recommendations are general guidance. Mandi prices shown here are "
    "sample values, not live market rates."
)

with st.sidebar:
    st.header("Farmer details")
    farmer_name = st.text_input("Your name (optional)")
    location = st.text_input("Village / District", placeholder="e.g. Meerut")
    crop = st.selectbox("Select your crop", ["Wheat", "Rice", "Sugarcane", "Mustard", "Potato", "Other"])
    season = st.selectbox("Growing season", ["Rabi", "Kharif", "Zaid"])
    land = st.number_input("Land size (acres)", min_value=0.0, value=1.0, step=0.5)

tab1, tab2, tab3 = st.tabs(["🌱 Crop guidance", "📊 Mandi price notebook", "📝 Farm notes"])

with tab1:
    st.subheader("Basic crop guidance")
    st.write(f"**Crop:** {crop}  |  **Season:** {season}  |  **Land:** {land:g} acre(s)")
    if crop == "Wheat":
        tips = [
            "Use a locally recommended wheat variety suited to your region.",
            "Prepare a fine, level seedbed and use certified seed.",
            "Irrigation timing depends on soil, weather and crop stage; ask your local agriculture officer for a field-specific schedule.",
            "Monitor weeds, rust and other diseases regularly."
        ]
    elif crop == "Rice":
        tips = [
            "Choose a variety suitable for your local water availability and season.",
            "Use healthy seed or seedlings and maintain proper field leveling.",
            "Avoid unnecessary standing water; manage irrigation according to local recommendations.",
            "Monitor pests and diseases and seek local advice before applying pesticides."
        ]
    elif crop == "Sugarcane":
        tips = [
            "Select a recommended variety and healthy, disease-free setts.",
            "Prepare furrows and maintain suitable spacing based on local guidance.",
            "Keep the field weed-free, especially during early growth.",
            "Monitor crop health and irrigation needs through the season."
        ]
    elif crop == "Mustard":
        tips = [
            "Use a locally recommended variety and timely sowing.",
            "Ensure a well-prepared seedbed and avoid excessive plant density.",
            "Monitor aphids and fungal diseases regularly.",
            "Follow local agriculture department advice for nutrient and water management."
        ]
    elif crop == "Potato":
        tips = [
            "Use certified, healthy seed tubers of a variety suited to your area.",
            "Prepare loose, well-drained soil and follow recommended spacing.",
            "Earth up plants at the recommended growth stage.",
            "Watch for late blight and seek local advice if symptoms appear."
        ]
    else:
        tips = [
            "Choose a crop variety recommended for your district and season.",
            "Use quality seed and test soil where possible.",
            "Plan irrigation and nutrients according to soil and crop stage.",
            "Ask your local Krishi Vigyan Kendra or agriculture officer for crop-specific advice."
        ]

    for tip in tips:
        st.markdown(f"- {tip}")

    st.warning("These are general tips, not a substitute for local agricultural advice or a soil test.")

with tab2:
    st.subheader("Mandi price notebook")
    st.write("Enter a price you received or checked. This app stores it only for this session.")
    col1, col2 = st.columns(2)
    with col1:
        market = st.text_input("Mandi name", placeholder="e.g. Meerut Mandi")
        price_crop = st.text_input("Crop / commodity", value=crop)
    with col2:
        price_date = st.date_input("Date checked", value=date.today())
        price = st.number_input("Price (₹ per quintal)", min_value=0.0, value=0.0, step=50.0)

    if st.button("Save price note"):
        if market.strip() and price_crop.strip() and price > 0:
            st.session_state.setdefault("price_notes", []).append({
                "Date": price_date.strftime("%d-%m-%Y"),
                "Mandi": market.strip(),
                "Crop": price_crop.strip(),
                "Price (₹/quintal)": price
            })
            st.success("Price note saved for this session.")
        else:
            st.error("Please enter the mandi, crop and a price greater than zero.")

    if st.session_state.get("price_notes"):
        st.dataframe(st.session_state["price_notes"], use_container_width=True)
    else:
        st.caption("No price notes saved yet.")

with tab3:
    st.subheader("Farm notes")
    note = st.text_area("Write a reminder, observation or question")
    if st.button("Save farm note"):
        if note.strip():
            st.session_state.setdefault("farm_notes", []).append(note.strip())
            st.success("Note saved for this session.")
        else:
            st.error("Please write a note first.")

    for i, saved_note in enumerate(st.session_state.get("farm_notes", []), start=1):
        st.markdown(f"**{i}.** {saved_note}")

st.divider()
st.caption("MandiMitra AI • Student prototype • Verify prices and farming decisions with trusted local sources.")
