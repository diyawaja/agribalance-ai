# AgriBalance AI

An early-warning prototype for crop oversupply, built for the ADAPTIX Open Innovation Hackathon.

**Live demo:** https://agribalance-ai.streamlit.app/

## The problem
When many farmers choose the same profitable crop, supply can exceed demand, prices crash and produce is wasted. Farmers rarely see what others nearby are planning to grow.

## What this prototype does
- Lets a farmer add a planting plan (crop and acres)
- Compares planned area with the usual area for onion, tomato and soybean
- Shows a Low, Medium or High oversupply risk, a chart, and the least crowded crop

Risk rule: more than 25% above usual is High, more than 10% is Medium, otherwise Low.

## Limits
- Uses sample data for a Nashik pilot idea
- Plans added in the app are not saved after a refresh
- Uses simple rules for now, not machine learning

## Planned next
Real mandi prices, saved farmer plans, satellite crop maps, machine learning forecasts and alerts for FPOs.

## Run it on your computer
    python -m pip install -r requirements.txt
    python -m streamlit run app.py
