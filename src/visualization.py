import plotly.express as px
import pandas as pd
import streamlit as st


def charts(result: dict, view: pd.DataFrame, stage: str):
    grid = view.pivot_table(index="device", columns="day", values="count", aggfunc="sum")
    st.plotly_chart(
        px.imshow(
            grid,
            aspect="auto",
            color_continuous_scale="Teal",
            title="Daily event volume by device",
            labels={"color": "Events"},
        )
    )
    hourly = view.groupby("timestamp")[["count", "expected"]].sum().reset_index()
    st.plotly_chart(
        px.line(
            hourly,
            x="timestamp",
            y=["count", "expected"],
            line_dash="variable",
            title="Observed and expected activity",
        )
    )
    st.subheader("Alert review queue")
    queue = view[view.forest_alert].sort_values(
        ["day", "forest_score", "timestamp", "device"], ascending=[True, False, True, True]
    )
    st.caption(
        f"{len(queue):,} selected alerts · {int((~queue.unusual).sum()):,} false positives · {view.rolling_alert.sum():,} rolling-baseline alerts."
    )
    if queue.empty:
        st.info("No selected device-hours meet this review policy.")
    else:
        st.dataframe(
            queue[
                [
                    "day",
                    "timestamp",
                    "device",
                    "count",
                    "expected",
                    "forest_score",
                    "maintenance",
                    "unusual",
                ]
            ],
            hide_index=True,
        )
    if stage == "Evaluation":
        st.dataframe(
            view.groupby(["maintenance", "unusual"])[["forest_alert", "rolling_alert"]].sum()
        )
