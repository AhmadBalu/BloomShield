"""BloomShield POC — Operator Dashboard (Streamlit).

Run:  streamlit run dashboard_app.py
Data: dashboard_data.json (exported from the executed notebook predictions).
"""
import json
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

HERE = Path(__file__).parent
H = 7
P90 = 2.33  # station-scale seasonal bloom threshold (µg/L), shown for context

st.set_page_config(page_title="BloomShield POC — Operator Dashboard", page_icon="🌊", layout="wide")

@st.cache_data
def load():
    d = json.loads((HERE / "dashboard_data.json").read_text())
    rows = pd.DataFrame(d["rows"])
    rows["date"] = pd.to_datetime(rows["date"])
    rows = rows.sort_values("date").reset_index(drop=True)
    hist = pd.DataFrame(rows["hist"].tolist(), index=rows["date"])
    return d, rows, hist

DATA, R, HIST = load()

# ---------- header ----------
m = DATA["meta"]
c1, c2, c3, c4 = st.columns(4)
c1.metric("Alert precision", f"{m['hits']/m['alerts']:.0%}")
c2.metric("Recall", f"{m['hits']/m['onsets']:.0%}")
c3.metric("Alert days", m["alerts"])
c4.metric("Real onsets", m["onsets"])
st.caption("Hold-out period (572 days, unseen in training) · Newport Beach Pier → Carlsbad SWRO · "
           "onset warning: bloom day within the next 7 days · proof of skill on free public data")

# ---------- day selection ----------
left, right = st.columns([1, 2], gap="large")

if "sel" not in st.session_state:
    st.session_state.sel = int(R.index[R["alert"] == 1][0])

with left:
    sel = st.slider("Scrub the timeline", 0, len(R) - 1, key="sel", format="")
    row = R.iloc[sel]
    date_str = row["date"].strftime("%a %d %b %Y")

    st.subheader(date_str)
    prob = float(row["prob"])
    st.metric("Predicted onset probability (next 7 days)", f"{prob:.1%}")
    st.progress(min(prob / 0.5, 1.0), text=f"action threshold 6.5% · gauge capped at 50%")

    st.markdown("### What the console shows")
    if row["alert"] == 1:
        win = R.iloc[sel + 1: sel + 1 + H]
        fb = win.index[win["actual_bloom"] == 1]
        if len(fb):
            o = R.loc[fb[0]]
            st.error(f"⚠️ **PRE-BLOOM WARNING ACTIVE** — raised on {date_str}. "
                     f"A bloom day did arrive {fb[0] - sel} days later "
                     f"({o['date'].strftime('%d %b %Y')}). Verify pretreatment readiness.")
        else:
            st.warning("⚠️ **PRE-BLOOM WARNING ACTIVE** — no bloom arrived in the 7-day window "
                       "(false alarm — cheap by design).")
    else:
        st.success("✅ **NO ACTIVE WARNING** — risk below the action threshold. Normal operations.")

    st.markdown("### Station facts")
    st.table(pd.DataFrame({
        "value": [f"{row['chl']:.2f} µg/L",
                  f"{row['chl']/0.6:.1f}×",
                  ("▲ +" if row["chl"] - HIST.iloc[sel].dropna().iloc[-8] >= 0 else "▼ ")
                  + f"{row['chl'] - HIST.iloc[sel].dropna().iloc[-8]:.2f} µg/L / wk",
                  "● ACTIVE" if row["alert"] == 1 else "○ idle"]},
        index=["Observed chl-a today", "vs seasonal normal (p50)",
               "7-day trend", "Alert state"]))

    # post-hoc verdict
    if row["alert"] == 1:
        win = R.iloc[sel + 1: sel + 1 + H]
        v = ("✓ HIT — bloom " + str(win.index[win['actual_bloom'] == 1][0] - sel) + " day(s) later"
             if (win["actual_bloom"] == 1).any() else "△ FALSE ALARM — no bloom in window")
        st.info("Post-hoc verdict: " + v)
    elif row["actual_onset"] == 1:
        st.info("Post-hoc verdict: ✗ MISSED — an onset occurred without an alert")
    else:
        st.info("Post-hoc verdict: ✓ QUIET — correctly no alert")

with right:
    st.markdown("### Chlorophyll — last 30 days (station observed, µg/L)")
    series = HIST.iloc[sel].dropna()
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=series.index, y=series.values, mode="lines",
                             line=dict(color="#4aa3df", width=3), name="observed chl-a"))
    fig.add_hline(y=P90, line=dict(color="#e2604f", dash="dash"),
                  annotation_text="seasonal bloom threshold (p90)", annotation_font_color="#e2604f")
    fig.update_layout(height=280, margin=dict(l=10, r=10, t=10, b=10),
                      yaxis_title="µg/L", template="plotly_dark",
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, width="stretch")

    st.markdown("### Alert log — every episode the console raised")
    log = pd.DataFrame(DATA["alert_log"])
    log["#"] = range(1, len(log) + 1)
    log["outcome"] = log["hit"].map({True: "✓ HIT", False: "△ false alarm"})
    log["bloom arrived"] = log.apply(
        lambda e: f"{e['bloom_date']} (+{e['days_ahead']}d)" if e["hit"] else "—", axis=1)
    show = log[["#", "start", "days", "max_prob", "outcome", "bloom arrived"]].rename(
        columns={"start": "first alert day", "days": "length (d)", "max_prob": "peak prob"})
    show["peak prob"] = show["peak prob"].map(lambda p: f"{p:.1%}")
    st.dataframe(show, width="stretch", height=380, hide_index=True)

    def _jump_next():
        nxt = R.index[(R.index > st.session_state.sel) & (R["alert"] == 1)]
        if len(nxt):
            st.session_state.sel = int(nxt[0])
    st.button("⏭ Jump to next alert day", on_click=_jump_next)

st.caption("Model: sklearn Pipeline(SimpleImputer → HistGradientBoosting) · threshold 6.5% · horizon 7 days · "
           "data: SCCOOS ERDDAP (free) · not a transferable accuracy claim")