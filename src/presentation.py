import pandas as pd
import plotly.express as px
import streamlit as st

TITLE = "Cybersecurity Threat Detection"
SERIES = "Defensive monitoring"
QUESTION = "Which unusual device-hours can a fixed daily review budget recover?"
ACTION = "Compare 20 and 40 reviews per day with the same scored hourly event counts."
SUMMARY = "Rank fictional aggregate activity using a learned anomaly score and a rolling deviation baseline. Evaluate review workload against simulator labels."
DATA = "60 pseudonymous devices report integer event counts once an hour for 30 days. Poisson activity follows work hours and weekend cycles. Scheduled maintenance and randomly injected dips or bursts sometimes look similar. No real identifiers or network access are involved."
PREP = "For each device and hour of day, shift counts back before averaging up to seven prior days. Require three available observations. Eligible rows before day 10 fit the detector; days 10–29 are evaluated. Maintenance and unusual labels are reserved for interpretation and scoring."
METHOD = "Fit an Isolation Forest on count, historical expectation, signed deviation and calendar features. Compare against absolute historical deviation. Convert both to training-score percentiles, apply the sensitivity cutoff and review up to the daily budget per method. Break score ties by timestamp and device."
INSIGHT = "A larger queue may recover more unusual hours while also consuming review time on ordinary maintenance. Review precision alongside recall and false positives per device-day."
LIMIT = "These are end-of-day rankings on synthetic aggregate counts. Maintenance can mimic unusual activity, and percentile ties can make queue order sensitive to the documented tie-break rule."
FUTURE = "Test season changes and analyst review costs in a longer simulation."
DECISION = "Daily review budget"
OPTIONS = ["20 reviews/day", "40 reviews/day", "5 reviews/day"]
SETTING = "Minimum training-score percentile"
RANGE = [80, 100, 95, 1]
SELECT = "device"
FILTER = "Device timeline and queue"
DIGITS = 3


def preview(prepared):
    return prepared


def explore(raw: pd.DataFrame):
    st.plotly_chart(px.box(raw, x="hour", y="count", title="Hourly event count distribution"))


def interpret(result: dict) -> str:
    scores = result["comparison"]
    return f"Isolation Forest sent {result['review_count']:,} device-hours for review. Precision was {scores.iloc[0, 0]:.1f}%, recall was {scores.iloc[0, 1]:.1f}%, and false positives averaged {scores.iloc[0, 2]:.3f} per device-day."
