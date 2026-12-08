"""
Personal Finance Lab v2 - with Learn/Practice/Apply pedagogy
Run: streamlit run app_v2.py --server.port 8502 --server.headless true
"""

import streamlit as st
import pandas as pd
import numpy as np
import sys, os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Page config
st.set_page_config(
    page_title="Personal Finance Lab v2",
    page_icon="money",
    layout="wide",
)

# CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem 2rem; border-radius: 12px; color: white;
        margin-bottom: 1.5rem;
    }
    .main-header h1 { margin: 0; font-size: 2rem; font-weight: 700; }
    .main-header p { margin: 0.5rem 0 0; opacity: 0.9; }
    .metric-card {
        background: white; border-radius: 8px; padding: 1rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.1); border-left: 4px solid #667eea;
        margin-bottom: 0.75rem;
    }
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white; border: none; border-radius: 8px; padding: 0.5rem 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("Personal Finance Lab v2")
st.sidebar.markdown("**Learn / Practice / Apply** structure with Garcia-Lin family scenarios")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Modules",
    [
        "Home",
        "Budget Planner (v3)",
        "Compound Interest",
        "Retirement Planner",
        "Buy vs Rent",
        "Portfolio Optimization",
        "Credit Card Payoff",
        "Tax Calculator",
        "Student Loan Planner",
        "FICO Score Simulator",
        "Insurance Needs",
    ],
    label_visibility="collapsed",
)

st.sidebar.markdown("---")
st.sidebar.markdown("""
**What's new in v2:**
- Learn/Practice/Apply structure
- Garcia-Lin family scenarios
- Algorithmic practice questions
- Behavior Matters boxes
- 2024-2026 research citations
""")

# Route
if page == "Home":
    from modules import home_v2
    home_v2.render()
elif page == "Budget Planner (v3)":
    from modules import budget_planner_v3
    budget_planner_v3.render()
elif page == "Compound Interest":
    from modules import compound_interest_mod
    compound_interest_mod.render()
elif page == "Retirement Planner":
    from modules import retirement_planner
    retirement_planner.render()
elif page == "Buy vs Rent":
    from modules import buy_vs_rent_mod
    buy_vs_rent_mod.render()
elif page == "Portfolio Optimization":
    from modules import portfolio_opt
    portfolio_opt.render()
elif page == "Credit Card Payoff":
    from modules import credit_card
    credit_card.render()
elif page == "Tax Calculator":
    from modules import tax_calculator
    tax_calculator.render()
elif page == "Student Loan Planner":
    from modules import student_loan
    student_loan.render()
elif page == "FICO Score Simulator":
    from modules import fico_simulator
    fico_simulator.render()
elif page == "Insurance Needs":
    from modules import insurance_needs
    insurance_needs.render()
