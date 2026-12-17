import streamlit as st
import pandas as pd

st.title("AgriBalance AI: Nashik pilot")
st.caption("Demo with SAMPLE data, not real farm records")

# Acres these farmers usually grow
usual = {"Onion": 100, "Tomato": 60, "Soybean": 80}

# Starting plans for this season
if "plans" not in st.session_state:
    st.session_state.plans = {"Onion": 135, "Tomato": 55, "Soybean": 60}

st.subheader("Add your planting plan")
crop = st.selectbox("Crop", list(usual))
acres = st.number_input("Acres", min_value=0.5, value=2.0, step=0.5)
if st.button("Submit"):
    st.session_state.plans[crop] += acres
    st.success("Plan added")

rows = []
for name in usual:
    planned = st.session_state.plans[name]
    change = (planned - usual[name]) / usual[name] * 100
    if change > 25:
        risk = "High"
    elif change > 10:
        risk = "Medium"
    else:
        risk = "Low"
    rows.append([name, usual[name], planned, round(change), risk])

table = pd.DataFrame(rows, columns=["Crop", "Usual acres",
                     "Planned acres", "Change %", "Risk"])
st.subheader("Oversupply risk")
st.dataframe(table, hide_index=True)
st.bar_chart(table.set_index("Crop")["Change %"])

best = table.sort_values("Change %").iloc[0]["Crop"]
st.info(f"Least crowded crop right now: {best}. "
        "Check soil, water and price before choosing it.")