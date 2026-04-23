import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

st.set_page_config(
    page_title="Mortgage Payment Calculator",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 Mortgage Payment Calculator & Amortization Visualizer")
st.markdown("Calculate your EMI, visualize your payment breakdown, and explore the full amortization schedule.")

# ── Sidebar Inputs ──────────────────────────────────────────────────────────
st.sidebar.header("Loan Parameters")

principal = st.sidebar.number_input(
    "Loan Amount (₹)",
    min_value=100_000,
    max_value=100_000_000,
    value=5_000_000,
    step=100_000,
    format="%d"
)

annual_rate = st.sidebar.number_input(
    "Annual Interest Rate (%)",
    min_value=1.0,
    max_value=30.0,
    value=8.5,
    step=0.1,
    format="%.1f"
)

loan_years = st.sidebar.slider(
    "Loan Tenure (Years)",
    min_value=1,
    max_value=30,
    value=20
)

start_year = st.sidebar.number_input(
    "Start Year",
    min_value=2000,
    max_value=2050,
    value=2025,
    step=1
)

# ── Core Calculation ─────────────────────────────────────────────────────────
def calculate_amortization(principal, annual_rate, loan_years, start_year):
    monthly_rate = annual_rate / 100 / 12
    n_payments = loan_years * 12

    if monthly_rate == 0:
        emi = principal / n_payments
    else:
        emi = principal * monthly_rate * (1 + monthly_rate) ** n_payments / \
              ((1 + monthly_rate) ** n_payments - 1)

    records = []
    balance = principal
    for month in range(1, n_payments + 1):
        interest_payment = balance * monthly_rate
        principal_payment = emi - interest_payment
        balance = max(0, balance - principal_payment)

        year = start_year + (month - 1) // 12
        month_of_year = ((month - 1) % 12) + 1
        month_name = pd.Timestamp(year=int(year), month=int(month_of_year), day=1).strftime("%b %Y")

        records.append({
            "Month": month,
            "Month Name": month_name,
            "Year": int(year),
            "EMI": round(emi, 2),
            "Principal Paid": round(principal_payment, 2),
            "Interest Paid": round(interest_payment, 2),
            "Balance": round(balance, 2),
            "Cumulative Principal": 0,
            "Cumulative Interest": 0,
        })

    df = pd.DataFrame(records)
    df["Cumulative Principal"] = df["Principal Paid"].cumsum().round(2)
    df["Cumulative Interest"] = df["Interest Paid"].cumsum().round(2)

    return df, emi


df, emi = calculate_amortization(principal, annual_rate, loan_years, start_year)
total_payment = emi * loan_years * 12
total_interest = total_payment - principal
interest_ratio = (total_interest / total_payment) * 100

# ── Summary Metrics ──────────────────────────────────────────────────────────
st.subheader("Summary")
col1, col2, col3, col4 = st.columns(4)

col1.metric("Monthly EMI", f"₹{emi:,.0f}")
col2.metric("Total Payment", f"₹{total_payment:,.0f}")
col3.metric("Total Interest", f"₹{total_interest:,.0f}", delta=f"{interest_ratio:.1f}% of total")
col4.metric("Loan Tenure", f"{loan_years} years")

st.divider()

# ── Charts ────────────────────────────────────────────────────────────────────
yearly_df = df.groupby("Year").agg(
    Principal_Paid=("Principal Paid", "sum"),
    Interest_Paid=("Interest Paid", "sum"),
    Balance=("Balance", "last")
).reset_index()

tab1, tab2, tab3 = st.tabs(["📊 Yearly Breakdown", "📈 Cumulative View", "🥧 Payment Composition"])

with tab1:
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=yearly_df["Year"], y=yearly_df["Principal_Paid"],
        name="Principal", marker_color="#185FA5"
    ))
    fig.add_trace(go.Bar(
        x=yearly_df["Year"], y=yearly_df["Interest_Paid"],
        name="Interest", marker_color="#D85A30"
    ))
    fig.update_layout(
        barmode="stack",
        xaxis_title="Year",
        yaxis_title="Amount (₹)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
        plot_bgcolor="white",
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(
        x=df["Month"], y=df["Cumulative Principal"],
        name="Cumulative Principal", fill="tozeroy",
        line=dict(color="#185FA5")
    ))
    fig2.add_trace(go.Scatter(
        x=df["Month"], y=df["Cumulative Interest"],
        name="Cumulative Interest", fill="tozeroy",
        line=dict(color="#D85A30")
    ))
    fig2.add_trace(go.Scatter(
        x=df["Month"], y=df["Balance"],
        name="Outstanding Balance", line=dict(color="#639922", dash="dash")
    ))
    fig2.update_layout(
        xaxis_title="Month Number",
        yaxis_title="Amount (₹)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
        plot_bgcolor="white",
        height=400
    )
    st.plotly_chart(fig2, use_container_width=True)

with tab3:
    fig3 = go.Figure(go.Pie(
        labels=["Principal", "Total Interest"],
        values=[principal, total_interest],
        marker_colors=["#185FA5", "#D85A30"],
        hole=0.4,
        textinfo="label+percent"
    ))
    fig3.update_layout(height=400)
    st.plotly_chart(fig3, use_container_width=True)

st.divider()

# ── Amortization Table ────────────────────────────────────────────────────────
st.subheader("Amortization Schedule")
view = st.radio("View by", ["Monthly", "Yearly"], horizontal=True)

if view == "Monthly":
    display_df = df[["Month Name", "EMI", "Principal Paid", "Interest Paid", "Balance"]].copy()
    display_df.columns = ["Month", "EMI (₹)", "Principal (₹)", "Interest (₹)", "Balance (₹)"]
    for col in ["EMI (₹)", "Principal (₹)", "Interest (₹)", "Balance (₹)"]:
        display_df[col] = display_df[col].apply(lambda x: f"{x:,.0f}")
else:
    display_df = yearly_df.copy()
    display_df.columns = ["Year", "Principal Paid (₹)", "Interest Paid (₹)", "Balance (₹)"]
    for col in ["Principal Paid (₹)", "Interest Paid (₹)", "Balance (₹)"]:
        display_df[col] = display_df[col].apply(lambda x: f"{x:,.0f}")

st.dataframe(display_df, use_container_width=True, height=300)

# ── Export ─────────────────────────────────────────────────────────────────
st.divider()
st.subheader("Export Schedule")
csv = df[["Month Name", "EMI", "Principal Paid", "Interest Paid", "Balance",
          "Cumulative Principal", "Cumulative Interest"]].to_csv(index=False)
st.download_button(
    label="⬇️ Download Full Schedule (CSV)",
    data=csv,
    file_name="amortization_schedule.csv",
    mime="text/csv"
)
