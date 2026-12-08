"""
Budget Planner v2 - Learn / Practice / Apply pedagogy
Maps to v4 textbook Ch2: Financial Statements, Budgets, and Goals
Mirrors 16E Worksheets 2.1 (Balance Sheet), 2.2 (Income Statement),
2.3 (Cash Budget), 2.4 (Budget Control).
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from utils.pedagogy_v2 import (
    pedagogy_header, reflection_box, concept_box, behavior_matters_box,
    financial_road_sign, you_can_do_it_now, scenario_box, quick_quiz,
)
from utils.scenarios_v2 import get_family, FAMILY
from utils.algo_questions_v2 import algo_question, try_another_button


def render():
    pedagogy_header("Budget Planner", "Ch2 - Financial Statements, Budgets, and Goals")

    # ── Behavior Matters ──
    behavior_matters_box(
        bias="Present Bias / Optimism Bias",
        description=(
            "When asked to estimate next month's spending, most people underestimate "
            "by 20-30%. We forget irregular expenses (car repairs, medical, gifts) "
            "and assume 'this month will be typical.' Thaler (2017 Nobel) called this "
            "'mental accounting' - we treat different money buckets as non-fungible, "
            "which leads to budgeting errors."
        ),
        application=(
            "Use the 50/30/20 framework below, but also add a 'Buffer' category for "
            "irregular expenses. Track for 3 months before assuming your budget is accurate."
        ),
    )

    # ── Reflection ──
    reflection_box(
        prompt=(
            "Before you start: What do you think the Garcia-Lin family spends per month "
            "on dining out? Take a guess. (We will reveal the actual number below.)"
        ),
        key="budget_reflection_dining",
        placeholder="Your $ guess...",
    )

    # ── Concept ──
    concept_box(
        title="The 50/30/20 Rule and Balance Sheet Basics",
        body=(
            "**Balance Sheet** = Assets - Liabilities = Net Worth\n\n"
            "**Income Statement** = Income - Expenses = Surplus/Deficit\n\n"
            "**Cash Budget** projects income vs. expenses month-by-month\n\n"
            "**Budget Control** compares actual vs. budgeted and tracks variance\n\n"
            "**50/30/20 Rule** (Warren & Tyagi 2005): 50% needs, 30% wants, 20% savings/debt. "
            "The Garcia-Lin family's actual split is approximately 62/23/15 - "
            "slightly over on needs, under on savings, because Denver housing is expensive."
        ),
        citation=(
            "Warren, E. & Tyagi, A.W. (2005). All Your Worth. "
            "CFPB Financial Well-Being Scale (2015, refined 2024). "
            "Fed SHED 2024: 73% adults 'doing okay' (down from prior years)."
        ),
    )

    # ── Financial Road Sign ──
    financial_road_sign(
        title="2024-2026: Emergency savings crisis",
        body=(
            "Fed SHED 2024 found 18% of adults could not cover a $400 emergency expense "
            "with cash or equivalent. This is up from 13% pre-pandemic. The Garcia-Lin "
            "family has $28,000 in liquid savings - better than average, but only "
            "~3.5 months of expenses (recommended: 6 months for dual-income households)."
        ),
    )

    # ── Calculator (4 sub-tabs like 16E ws02.1-2.4) ──
    st.markdown("---")
    st.markdown("## Practice: Interactive Calculator")
    tab1, tab2, tab3, tab4 = st.tabs([
        "Balance Sheet", "Income Statement", "Cash Budget", "Budget Control"
    ])

    # ── Tab 1: Balance Sheet ──
    with tab1:
        st.markdown("### Balance Sheet (Worksheet 2.1)")
        st.caption("Assets - Liabilities = Net Worth")
        
        col_a, col_l = st.columns(2)
        with col_a:
            st.markdown("**Assets**")
            liquid = st.number_input("Cash + Checking + Savings", 0, 10000000, 32200, step=1000, key="bs_liquid")
            investments = st.number_input("Brokerage + Retirement", 0, 10000000, 263000, step=5000, key="bs_invest")
            re_5029 = st.number_input("Real Estate (home value)", 0, 10000000, 620000, step=10000, key="bs_re")
            other_assets = st.number_input("Other (vehicles, 529s, etc.)", 0, 10000000, 57400, step=1000, key="bs_other")
            total_assets = liquid + investments + re_5029 + other_assets
            st.metric("Total Assets", f"${total_assets:,.0f}")
        
        with col_l:
            st.markdown("**Liabilities**")
            mortgage = st.number_input("Mortgage Balance", 0, 10000000, 412000, step=5000, key="bs_mortgage")
            student_loans = st.number_input("Student Loans", 0, 10000000, 34000, step=1000, key="bs_sl")
            credit_cards = st.number_input("Credit Card Balances", 0, 10000000, 0, step=500, key="bs_cc")
            auto_loans = st.number_input("Auto Loans/Leases", 0, 10000000, 0, step=500, key="bs_al")
            other_debt = st.number_input("Other Debt", 0, 10000000, 0, step=500, key="bs_other_debt")
            total_liab = mortgage + student_loans + credit_cards + auto_loans + other_debt
            st.metric("Total Liabilities", f"${total_liab:,.0f}")
        
        net_worth = total_assets - total_liab
        st.markdown("---")
        st.metric("Net Worth", f"${net_worth:,.0f}")
        
        # Visual: assets vs liabilities bar
        fig = go.Figure(data=[
            go.Bar(name="Assets", x=["Assets"], y=[total_assets], marker_color="#16a34a"),
            go.Bar(name="Liabilities", x=["Liabilities"], y=[total_liab], marker_color="#dc2626"),
            go.Bar(name="Net Worth", x=["Net Worth"], y=[net_worth], marker_color="#3b82f6"),
        ])
        fig.update_layout(title="Balance Sheet Visualization", height=350)
        st.plotly_chart(fig, use_container_width=True)

    # ── Tab 2: Income Statement ──
    with tab2:
        st.markdown("### Income Statement (Worksheet 2.2)")
        st.caption("Income - Expenses = Surplus/Deficit")
        
        col_i, col_e = st.columns(2)
        with col_i:
            st.markdown("**Monthly Income**")
            salary = st.number_input("Take-Home Pay", 0, 100000, 12480, step=500, key="is_salary")
            side = st.number_input("Side Income", 0, 50000, 0, step=200, key="is_side")
            bonus = st.number_input("Bonus (monthly avg)", 0, 20000, 0, step=100, key="is_bonus")
            invest_inc = st.number_input("Investment Income", 0, 10000, 80, step=20, key="is_invest")
            other_inc = st.number_input("Other (SS, pension)", 0, 10000, 1450, step=50, key="is_other")
            total_inc = salary + side + bonus + invest_inc + other_inc
            st.metric("Total Income", f"${total_inc:,.0f}")
        
        with col_e:
            st.markdown("**Monthly Expenses**")
            housing = st.number_input("Housing (P+I+Tax+Ins)", 0, 20000, 2790, step=100, key="is_housing")
            food = st.number_input("Food & Groceries", 0, 10000, 980, step=50, key="is_food")
            transport = st.number_input("Transportation", 0, 10000, 729, step=50, key="is_transport")
            utilities = st.number_input("Utilities", 0, 5000, 285, step=25, key="is_utilities")
            insurance = st.number_input("Insurance (non-housing)", 0, 5000, 410, step=50, key="is_insurance")
            dining = st.number_input("Dining Out", 0, 5000, 320, step=50, key="is_dining")
            personal = st.number_input("Personal Care", 0, 2000, 85, step=10, key="is_personal")
            savings = st.number_input("Savings/Investing", 0, 10000, 800, step=100, key="is_savings")
            other_exp = st.number_input("Other (childcare, activities, etc.)", 0, 10000, 1135, step=50, key="is_other_exp")
            total_exp = housing + food + transport + utilities + insurance + dining + personal + savings + other_exp
            st.metric("Total Expenses", f"${total_exp:,.0f}")
        
        surplus = total_inc - total_exp
        st.markdown("---")
        st.metric("Monthly Surplus / (Deficit)", f"${surplus:,.0f}")
        if surplus < 0:
            st.error("Deficit - expenses exceed income. See recommendations below.")
        elif surplus < 200:
            st.warning("Thin margin. Build emergency buffer before increasing discretionary spending.")
        else:
            st.success("Healthy surplus. Direct toward goals (retirement, 529s, emergency fund).")
        
        # 50/30/20 analysis
        st.markdown("#### 50/30/20 Analysis")
        needs = housing + food + transport + utilities + insurance + other_exp
        wants = dining + personal
        savings_total = savings
        total_for_split = needs + wants + savings_total
        if total_for_split > 0:
            split_df = pd.DataFrame({
                "Category": ["Needs (50%)", "Wants (30%)", "Savings (20%)"],
                "Actual %": [needs/total_for_split*100, wants/total_for_split*100, savings_total/total_for_split*100],
                "Recommended %": [50, 30, 20],
            })
            st.dataframe(split_df, use_container_width=True, hide_index=True)

    # ── Tab 3: Cash Budget ──
    with tab3:
        st.markdown("### Cash Budget (Worksheet 2.3)")
        st.caption("Project income vs. expenses over the next 6 months")
        st.info("In a full implementation, this tab would let you enter projected "
                "income/expenses for each of the next 6 months, with variance "
                "tracking against the Income Statement. For now, see the 16E ws02.3 "
                "Excel worksheet for the template.")
        
        # Simple projection: current monthly figures x 6 months
        if st.button("Use Garcia-Lin family data for projection", key="cb_load"):
            st.session_state["is_salary"] = 12480
            st.session_state["is_other"] = 1450
            st.session_state["is_housing"] = 2790
            st.session_state["is_food"] = 980
            st.session_state["is_transport"] = 729
            st.session_state["is_utilities"] = 285
            st.session_state["is_insurance"] = 410
            st.session_state["is_dining"] = 320
            st.session_state["is_personal"] = 85
            st.session_state["is_savings"] = 800
            st.session_state["is_other_exp"] = 1135
            st.success("Loaded! Switch to Income Statement tab to see the family's numbers.")

    # ── Tab 4: Budget Control ──
    with tab4:
        st.markdown("### Budget Control (Worksheet 2.4)")
        st.caption("Compare actual vs. budgeted - track variance")
        st.info("In a full implementation, this tab would let you enter actuals "
                "and see variance from budget. For now, use 16E ws02.4 template.")

    # ── Scenario: Garcia-Lin Family ──
    scenario_box(
        module="budget_planner",
        scenario_text=(
            "**The Garcia-Lin family's actual financials:**\n\n"
            f"- Household take-home (monthly): **${FAMILY.household_take_home_monthly:,.0f}**\n"
            f"- Total assets: **${FAMILY.assets.total:,.0f}**\n"
            f"- Total liabilities: **${FAMILY.liabilities.total:,.0f}**\n"
            f"- Net worth: **${FAMILY.net_worth:,.0f}**\n"
            f"- Monthly expenses: **${FAMILY.expenses.total_monthly:,.0f}**\n"
            f"- Dining out (actual): **${FAMILY.expenses.dining_out:,.0f}/mo**\n\n"
            "Click below to load the family's actual numbers into the calculator above."
        ),
        scenario_data={
            "bs_liquid": 32200, "bs_invest": 263000, "bs_re": 620000, "bs_other": 57400,
            "bs_mortgage": 412000, "bs_sl": 34000, "bs_cc": 0, "bs_al": 0, "bs_other_debt": 0,
            "is_salary": 12480, "is_side": 0, "is_bonus": 0, "is_invest": 80, "is_other": 1450,
            "is_housing": 2790, "is_food": 980, "is_transport": 729, "is_utilities": 285,
            "is_insurance": 410, "is_dining": 320, "is_personal": 85, "is_savings": 800,
            "is_other_exp": 1135,
        },
    )

    # ── Algorithmic Question ──
    algo_question(
        template=(
            "The Garcia-Lin family has a monthly take-home of ${income:,.0f}. "
            "Their housing expenses (mortgage P+I + property tax + insurance) total "
            "${housing:,.0f}/mo. What is their housing expense ratio "
            "(housing / take-home), expressed as a percentage?"
        ),
        params={
            "income": lambda rng: int(rng.integers(5500, 7500)),
            "housing": lambda rng: int(rng.integers(2400, 3100)),
        },
        answer_fn=lambda p: round(p["housing"] / p["income"] * 100, 1),
        answer_label="Housing expense ratio (%)",
        tolerance=0.5,
        key="ch2_housing_ratio_q1",
    )

    # ── You Can Do It Now ──
    you_can_do_it_now(
        action=(
            "1. Download your bank's last 3 months of transactions.\n"
            "2. Categorize each transaction into Needs / Wants / Savings.\n"
            "3. Calculate your actual 50/30/20 split.\n"
            "4. Identify one 'Wants' category where you could cut 10% next month."
        ),
        time_estimate="15 minutes",
    )

    # ── Quick Quiz ──
    quick_quiz(
        questions=[
            {
                "question": "What is the formula for net worth?",
                "options": ["Assets + Liabilities", "Assets - Liabilities",
                           "Income - Expenses", "Assets / Liabilities"],
                "answer": "Assets - Liabilities",
                "explanation": "Net worth = what you own minus what you owe.",
            },
            {
                "question": "Under the 50/30/20 rule, what category is dining out?",
                "options": ["Needs", "Wants", "Savings", "Depends on income"],
                "answer": "Wants",
                "explanation": "Dining out is discretionary - it is a Want, not a Need.",
            },
            {
                "question": "Fed SHED 2024 found what % of US adults could not cover a $400 emergency with cash?",
                "options": ["5%", "10%", "18%", "25%"],
                "answer": "18%",
                "explanation": "18% in 2024, up from 13% pre-pandemic.",
            },
            {
                "question": "What is the CFPB Financial Well-Being Scale?",
                "options": [
                    "A credit score variant",
                    "A 10-item self-assessment of financial well-being",
                    "A budgeting app",
                    "A tax bracket calculator",
                ],
                "answer": "A 10-item self-assessment of financial well-being",
                "explanation": "Developed by CFPB in 2015, refined 2024. The discipline's standard outcome measure.",
            },
        ],
        key="budget_quiz_v2",
    )
