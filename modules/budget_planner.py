"""
Budget Planner — refactored with Learn / Practice / Apply pedagogy
=================================================================
Maps to v4 textbook Ch2: Financial Statements, Budgets, and Goals
Mirrors 16E Worksheets 2.1 (Balance Sheet), 2.2 (Income Statement),
2.3 (Cash Budget), 2.4 (Budget Control).

Teaching flow:
    Reflection → Behavior Matters → Concept → Calculator (4 sub-tabs)
    → Scenario (Garcia-Lin family) → Algorithmic Question → Quick Quiz
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from typing import Dict

from utils.pedagogy import (
    pedagogy_header, reflection_box, concept_box, behavior_matters_box,
    financial_road_sign, you_can_do_it_now, scenario_box, quick_quiz,
)
from utils.scenarios import get_family, FAMILY
from utils.algo_questions import algo_question, try_another_button


def render():
    pedagogy_header("📊 Budget Planner", "Ch2 — Financial Statements, Budgets, and Goals")

    # ────────────────────────────────────────────────────────────
    # REFLECTION — activates prior experience
    # ────────────────────────────────────────────────────────────
    reflection_box(
        prompt="Before you start: Roughly how much do you think you spend "
               "each month on dining out? Take a guess — we'll come back to it.",
        key="budget_reflection_dining"
    )

    # ────────────────────────────────────────────────────────────
    # BEHAVIOR MATTERS — opens the chapter
    # ────────────────────────────────────────────────────────────
    behavior_matters_box(
        bias="Optimism Bias in Budgeting",
        description=(
            "When asked to predict future spending, most people systematically "
            "underestimate discretionary categories (dining out, entertainment, "
            "shopping) by 20–40%. This is optimism bias — we believe 'this month "
            "will be different.' The fix is not willpower but *tracking*: "
            "writing down what you actually spend for 30 days typically reveals "
            "20%+ more spending than people estimated.\n\n"
            "Klontz et al. (2008) showed that money scripts (unconscious beliefs "
            "about money) drive spending behavior. 'Money avoidance' scripts "
            "predict under-tracking and over-spending."
        ),
        example=(
            "Maria Garcia thought she spent about $200/month on dining out. "
            "After tracking for 30 days, the actual figure was $320 — a "
            "60% underestimate. This is the textbook optimism bias pattern."
        )
    )

    # ────────────────────────────────────────────────────────────
    # CONCEPT — the Learn It component
    # ────────────────────────────────────────────────────────────
    concept_box(
        title="The 50/30/20 Rule and the Four Financial Statements",
        body="""
Personal finance rests on four core statements (like accounting, but for households):

**1. Balance Sheet** (net worth statement)
```
    Assets  −  Liabilities  =  Net Worth
```
- **Liquid assets**: cash, checking, savings, money market
- **Investments**: stocks, bonds, mutual funds, retirement accounts
- **Real property**: home, car, other real estate
- **Liabilities**: mortgage, student loans, credit cards, auto loans

**2. Income Statement** (cash flow over a period)
```
    Income  −  Expenses  =  Cash Flow (surplus or deficit)
```

**3. Cash Budget** (forward-looking plan for next month / year)

**4. Budget Control** (compare plan vs actual — variance analysis)

### The 50/30/20 Rule (Senator Elizabeth Warren, *All Your Worth*, 2005)

A simple starting heuristic for allocating after-tax income:

| Category | % of after-tax income | Examples |
|----------|----------------------|----------|
| **Needs** | 50% | Housing, utilities, groceries, insurance, minimum debt payments |
| **Wants** | 30% | Dining out, entertainment, travel, hobbies |
| **Savings/Debt payoff** | 20% | Emergency fund, retirement, extra debt payments |

This is a *starting point*, not a rule. High-cost-of-living areas (NYC, SF) may
need 60% for needs; high earners may save 40%+.

### Research basis
- CFPB Financial Well-Being Scale (2015, refined 2023-2024) measures whether
  your financial situation gives you *control* and *freedom* — not just a number.
- Fed SHED 2024 (released May 2026): 73% of adults "doing okay" — down from
  prior years. The lowest-FWB share increased.
        """,
        icon="💡"
    )

    # ────────────────────────────────────────────────────────────
    # FINANCIAL ROAD SIGN — current event
    # ────────────────────────────────────────────────────────────
    financial_road_sign(
        title="Fed SHED 2024: Emergency Savings Crisis",
        body=(
            "The Federal Reserve's 2024 Survey of Household Economics and "
            "Decisionmaking (released May 2026) found that 18% of adults "
            "would not cover a $400 emergency expense using cash or equivalent. "
            "The share with the lowest CFPB Financial Well-Being scores "
            "increased year-over-year. This makes the budgeting + emergency "
            "savings module not just academic — it's the single most impactful "
            "financial behavior most students can adopt."
        )
    )

    # ────────────────────────────────────────────────────────────
    # CALCULATOR — the Practice It component
    # 4 tabs mirroring 16E Worksheets 2.1, 2.2, 2.3, 2.4
    # ────────────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("## 🧮 Practice — Interactive Calculator")

    tab1, tab2, tab3, tab4 = st.tabs([
        "📋 Balance Sheet (2.1)",
        "💵 Income Statement (2.2)",
        "📅 Cash Budget (2.3)",
        "🎯 Budget Control (2.4)",
    ])

    with tab1:
        _render_balance_sheet()
    with tab2:
        _render_income_statement()
    with tab3:
        _render_cash_budget()
    with tab4:
        _render_budget_control()

    # ────────────────────────────────────────────────────────────
    # APPLY IT — scenario with Garcia-Lin family
    # ────────────────────────────────────────────────────────────
    scenario_box(
        module="budget_planner",
        scenario_text=f"""
**The Garcia-Lin Family — Denver, CO**

Maria Garcia (42, marketing manager, $92K) and David Lin (44, software engineer, $128K)
live in Denver with their two children (Sofia 14, Lucas 8) and David's mother Mei (71).

Their current monthly situation:
- Take-home pay: ~${FAMILY.household_gross_income_monthly * 0.72:,.0f}
- Liquid savings: ${FAMILY.assets.liquid_savings:,.0f} (below 6-month buffer of ${FAMILY.expenses.total_monthly * 6:,.0f})
- Monthly expenses: ${FAMILY.expenses.total_monthly:,.0f}

**Your task**: Use the calculator above to answer:
1. What is their current savings rate?
2. How many months to build a 6-month emergency fund?
3. Where is the biggest variance vs the 50/30/20 rule?
        """,
        use_family_button=True,
        family_loader=_load_family_into_calculator,
    )

    # ────────────────────────────────────────────────────────────
    # ALGORITHMIC QUESTION — randomized practice
    # ────────────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("### 🔢 Practice with Randomized Numbers")
    st.caption("Each student gets different numbers — same method, different inputs.")
    
    algo_question(
        template=(
            "A household has monthly take-home of ${income:,.0f}. "
            "Their monthly housing expenses (mortgage + property tax + insurance) "
            "total ${housing:,.0f}. What is their housing expense ratio "
            "(housing / take-home, as %)? Round to 1 decimal place."
        ),
        params={
            "income": lambda rng: int(rng.randint(4500, 7500)),
            "housing": lambda rng: int(rng.randint(1800, 2800)),
        },
        answer_fn=lambda p: round(p["housing"] / p["income"] * 100, 1),
        answer_label="Housing expense ratio (%)",
        tolerance=0.5,
        key="ch2_housing_ratio_q1"
    )
    try_another_button("ch2_housing_ratio_q1")

    # ────────────────────────────────────────────────────────────
    # YOU CAN DO IT NOW — actionable step
    # ────────────────────────────────────────────────────────────
    you_can_do_it_now(
        steps=[
            "Open your bank's mobile app or website",
            "Write down last month's total spending (one number)",
            "Compare it to your take-home pay — what's your actual savings rate?",
        ],
        key_suffix="budget"
    )

    # ────────────────────────────────────────────────────────────
    # QUICK QUIZ — concept consolidation
    # ────────────────────────────────────────────────────────────
    quick_quiz(
        questions=[
            {
                "question": "Which of the following is the correct formula for net worth?",
                "options": [
                    "Income − Expenses",
                    "Assets − Liabilities",
                    "Assets + Liabilities",
                    "Income / Expenses",
                ],
                "answer": 1,
                "explanation": (
                    "Net worth = Assets − Liabilities. Income − Expenses gives "
                    "cash flow, not net worth."
                ),
            },
            {
                "question": "Under the 50/30/20 rule, what category do minimum debt payments fall into?",
                "options": ["Needs", "Wants", "Savings", "Other"],
                "answer": 0,
                "explanation": (
                    "Minimum debt payments are contractual obligations — they're Needs. "
                    "Extra payments toward debt payoff count as Savings."
                ),
            },
            {
                "question": (
                    "According to Fed SHED 2024, what percentage of US adults "
                    "could not cover a $400 emergency with cash?"
                ),
                "options": ["5%", "12%", "18%", "25%"],
                "answer": 2,
                "explanation": (
                    "18% — released May 2026. This is the lowest-FWB share, "
                    "which increased year-over-year."
                ),
            },
        ],
        key="budget_quiz"
    )


# ══════════════════════════════════════════════════════════════
# Sub-renderers — the four 16E-aligned worksheets
# ══════════════════════════════════════════════════════════════

def _render_balance_sheet():
    """Worksheet 2.1 — Balance Sheet."""
    st.markdown("**Worksheet 2.1 — Balance Sheet (Net Worth Statement)**")
    st.caption("Snapshot of what you own and owe — as of a specific date.")
    
    col_d, col_n = st.columns([2, 1])
    with col_d:
        as_of_date = st.date_input("As of date", key="bs_date")
    with col_n:
        name = st.text_input("Your name(s)", placeholder="e.g., Maria & David", key="bs_name")
    
    st.markdown("#### Assets")
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("**Liquid Assets**")
        cash = st.number_input("Cash on hand", 0, 100000, 0, 50, key="bs_cash")
        checking = st.number_input("Cash in checking", 0, 100000, 0, 50, key="bs_checking")
        savings = st.number_input("Savings accounts", 0, 1000000, 0, 100, key="bs_savings")
        mma = st.number_input("Money market / deposits", 0, 1000000, 0, 100, key="bs_mma")
        cd = st.number_input("CDs (<1 yr)", 0, 1000000, 0, 100, key="bs_cd")
        total_liquid = cash + checking + savings + mma + cd
        st.metric("Total Liquid Assets", f"${total_liquid:,.0f}")
    
    with col_b:
        st.markdown("**Investments**")
        stocks = st.number_input("Stocks", 0, 10000000, 0, 1000, key="bs_stocks")
        bonds = st.number_input("Bonds", 0, 10000000, 0, 1000, key="bs_bonds")
        mutual = st.number_input("Mutual funds", 0, 10000000, 0, 1000, key="bs_mutual")
        retirement = st.number_input("Retirement funds (401k/IRA)", 0, 10000000, 0, 1000, key="bs_retire")
        crypto = st.number_input("Crypto", 0, 1000000, 0, 100, key="bs_crypto")
        total_inv = stocks + bonds + mutual + retirement + crypto
        st.metric("Total Investments", f"${total_inv:,.0f}")
    
    col_c, col_d2 = st.columns(2)
    with col_c:
        st.markdown("**Real Property**")
        home = st.number_input("Primary residence", 0, 10000000, 0, 10000, key="bs_home")
        car = st.number_input("Auto(s)", 0, 1000000, 0, 1000, key="bs_car")
        other_re = st.number_input("Other real estate", 0, 10000000, 0, 1000, key="bs_other_re")
        total_re = home + car + other_re
        st.metric("Total Real Property", f"${total_re:,.0f}")
    
    with col_d2:
        st.markdown("**Liabilities**")
        mortgage = st.number_input("Mortgage balance", 0, 10000000, 0, 1000, key="bs_mortgage")
        student_loan = st.number_input("Student loans", 0, 500000, 0, 500, key="bs_sl")
        cc_debt = st.number_input("Credit card balances", 0, 100000, 0, 100, key="bs_cc")
        auto_loan = st.number_input("Auto loans", 0, 100000, 0, 100, key="bs_al")
        other_debt = st.number_input("Other liabilities", 0, 100000, 0, 100, key="bs_other_debt")
        total_liab = mortgage + student_loan + cc_debt + auto_loan + other_debt
        st.metric("Total Liabilities", f"${total_liab:,.0f}")
    
    total_assets = total_liquid + total_inv + total_re
    net_worth = total_assets - total_liab
    
    st.markdown("---")
    col_m1, col_m2, col_m3 = st.columns(3)
    col_m1.metric("Total Assets", f"${total_assets:,.0f}")
    col_m2.metric("Total Liabilities", f"${total_liab:,.0f}")
    col_m3.metric("Net Worth", f"${net_worth:,.0f}")
    
    # Store for budget control tab
    st.session_state["bs_total_assets"] = total_assets
    st.session_state["bs_total_liab"] = total_liab
    st.session_state["bs_net_worth"] = net_worth


def _render_income_statement():
    """Worksheet 2.2 — Income Statement."""
    st.markdown("**Worksheet 2.2 — Income Statement (Cash Flow)**")
    st.caption("Income − Expenses over a period (typically monthly or annual).")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### Income (monthly)")
        salary = st.number_input("Take-home salary", 0, 100000, 5000, 100, key="is_salary")
        side = st.number_input("Side income / freelance", 0, 50000, 0, 50, key="is_side")
        bonus = st.number_input("Bonus (monthly avg)", 0, 50000, 0, 50, key="is_bonus")
        invest_inc = st.number_input("Investment income", 0, 50000, 0, 50, key="is_invest")
        other_inc = st.number_input("Other income", 0, 50000, 0, 50, key="is_other")
        total_income = salary + side + bonus + invest_inc + other_inc
        st.metric("Total Monthly Income", f"${total_income:,.0f}")
    
    with col2:
        st.markdown("#### Expenses (monthly)")
        housing = st.number_input("Housing (rent/mortgage/tax/ins)", 0, 20000, 1800, 50, key="is_housing")
        food = st.number_input("Food & groceries", 0, 5000, 600, 50, key="is_food")
        transport = st.number_input("Transportation", 0, 5000, 400, 50, key="is_transport")
        utilities = st.number_input("Utilities & internet", 0, 2000, 250, 25, key="is_utilities")
        insurance = st.number_input("Insurance premiums", 0, 5000, 300, 50, key="is_insurance")
        dining = st.number_input("Dining out & entertainment", 0, 5000, 400, 50, key="is_dining")
        personal = st.number_input("Personal care", 0, 2000, 100, 25, key="is_personal")
        savings = st.number_input("Savings & investment", 0, 10000, 500, 50, key="is_savings")
        other_exp = st.number_input("Other", 0, 5000, 200, 25, key="is_other_exp")
        total_expenses = housing + food + transport + utilities + insurance + \
                         dining + personal + savings + other_exp
        st.metric("Total Monthly Expenses", f"${total_expenses:,.0f}")
    
    cash_flow = total_income - total_expenses
    savings_rate = (cash_flow / total_income * 100) if total_income > 0 else 0
    
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    col1.metric("Monthly Cash Flow", f"${cash_flow:,.0f}",
                delta="surplus" if cash_flow >= 0 else "deficit")
    col2.metric("Savings Rate", f"{savings_rate:.1f}%")
    col3.metric("Annual Cash Flow", f"${cash_flow * 12:,.0f}")
    
    # Reflection callback
    if "budget_reflection_dining" in st.session_state:
        guess = st.session_state["budget_reflection_dining"]
        if guess and guess.strip():
            st.info(f"📌 **Your reflection**: You guessed dining out = \"{guess}\". "
                    f"Your actual entered above: ${dining:,.0f}. How close was your guess?")
    
    # Store for budget control
    st.session_state["is_total_income"] = total_income
    st.session_state["is_total_expenses"] = total_expenses
    st.session_state["is_cash_flow"] = cash_flow
    st.session_state["is_housing"] = housing
    st.session_state["is_dining"] = dining


def _render_cash_budget():
    """Worksheet 2.3 — Cash Budget (forward-looking)."""
    st.markdown("**Worksheet 2.3 — Cash Budget (Forward-Looking Plan)**")
    st.caption("Plan next month's income and expenses — then compare to actual.")
    
    if "is_total_income" in st.session_state:
        prev_income = st.session_state["is_total_income"]
        prev_expenses = st.session_state.get("is_total_expenses", 0)
        st.info(f"💡 Pulling from Income Statement: Income ${prev_income:,.0f}, "
                f"Expenses ${prev_expenses:,.0f}")
    
    st.markdown("#### Set targets for next month")
    target_income = st.number_input(
        "Target income", 0, 100000, 
        int(st.session_state.get("is_total_income", 5000)),
        100, key="cb_target_income"
    )
    
    st.markdown("##### Expense targets (% of income)")
    col1, col2, col3 = st.columns(3)
    with col1:
        needs_pct = st.slider("Needs (%)", 0, 100, 50, key="cb_needs_pct")
    with col2:
        wants_pct = st.slider("Wants (%)", 0, 100, 30, key="cb_wants_pct")
    with col3:
        save_pct = st.slider("Savings (%)", 0, 100, 20, key="cb_save_pct")
    
    total_pct = needs_pct + wants_pct + save_pct
    if total_pct != 100:
        st.warning(f"⚠️ Total = {total_pct}% (should equal 100%)")
    else:
        st.success(f"✅ Budget balances at 100%")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Needs ($)", f"${target_income * needs_pct / 100:,.0f}")
    col2.metric("Wants ($)", f"${target_income * wants_pct / 100:,.0f}")
    col3.metric("Savings ($)", f"${target_income * save_pct / 100:,.0f}")
    
    # Visualize
    fig = go.Figure(data=[go.Pie(
        labels=["Needs", "Wants", "Savings"],
        values=[needs_pct, wants_pct, save_pct],
        hole=0.4,
        marker_colors=["#3b82f6", "#f59e0b", "#16a34a"],
    )])
    fig.update_layout(
        title="Your Budget Allocation",
        height=350,
        showlegend=True,
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Store
    st.session_state["cb_needs_pct"] = needs_pct
    st.session_state["cb_wants_pct"] = wants_pct
    st.session_state["cb_save_pct"] = save_pct


def _render_budget_control():
    """Worksheet 2.4 — Budget Control (plan vs actual variance)."""
    st.markdown("**Worksheet 2.4 — Budget Control (Variance Analysis)**")
    st.caption("Compare planned budget to actual spending. Positive variance = under budget.")
    
    if "is_total_expenses" not in st.session_state:
        st.info("👈 Complete the Income Statement tab first to populate this comparison.")
        return
    
    planned = st.session_state.get("is_total_expenses", 0)
    actual = st.number_input(
        "Actual total expenses this month",
        0, 100000, int(planned), 50, key="bc_actual"
    )
    
    variance = planned - actual  # positive = under budget
    variance_pct = (variance / planned * 100) if planned > 0 else 0
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Planned", f"${planned:,.0f}")
    col2.metric("Actual", f"${actual:,.0f}")
    col3.metric(
        "Variance", f"${variance:,.0f}",
        delta=f"{variance_pct:+.1f}%",
        delta_color="normal" if variance >= 0 else "inverse"
    )
    
    # Variance interpretation
    if variance > 0:
        st.success(f"🎉 Under budget by ${variance:,.0f} ({variance_pct:.1f}%). "
                  f"Redirect this to emergency savings or extra debt payment.")
    elif variance < 0:
        st.error(f"⚠️ Over budget by ${-variance:,.0f} ({-variance_pct:.1f}%). "
                 f"Look at which category went over — usually dining out or "
                 f"unexpected repairs.")
    else:
        st.info("On budget exactly.")
    
    # Category breakdown (optional)
    st.markdown("#### Drill-down: where did the variance come from?")
    st.caption("Enter your top 3 expense categories' actual vs planned:")
    
    categories = ["Housing", "Food", "Dining out", "Transportation", "Other"]
    planned_defaults = [1800, 600, 400, 400, 200]
    
    var_data = []
    for cat, pd_val in zip(categories, planned_defaults):
        col1, col2 = st.columns(2)
        with col1:
            p = st.number_input(f"{cat} planned", 0, 10000, pd_val, 50,
                                key=f"bc_plan_{cat}")
        with col2:
            a = st.number_input(f"{cat} actual", 0, 10000, pd_val, 50,
                                key=f"bc_actual_{cat}")
        var_data.append({"Category": cat, "Planned": p, "Actual": a, "Variance": p - a})
    
    df = pd.DataFrame(var_data)
    st.dataframe(df, use_container_width=True, hide_index=True)


# ══════════════════════════════════════════════════════════════
# Family data loader
# ══════════════════════════════════════════════════════════════

def _load_family_into_calculator():
    """Populate the budget calculator with Garcia-Lin family data."""
    st.session_state["bs_cash"] = 200
    st.session_state["bs_checking"] = 4200
    st.session_state["bs_savings"] = 18600
    st.session_state["bs_mma"] = 5000
    st.session_state["bs_cd"] = 0
    st.session_state["bs_stocks"] = 6500
    st.session_state["bs_bonds"] = 0
    st.session_state["bs_mutual"] = 12000
    st.session_state["bs_retire"] = 231000  # Maria 84k + David 147k
    st.session_state["bs_crypto"] = 4200
    st.session_state["bs_home"] = 720000
    st.session_state["bs_car"] = 14000
    st.session_state["bs_other_re"] = 0
    st.session_state["bs_mortgage"] = 412000
    st.session_state["bs_sl"] = 34000
    st.session_state["bs_cc"] = 0
    st.session_state["bs_al"] = 0
    st.session_state["bs_other_debt"] = 0
    
    # Income statement
    st.session_state["is_salary"] = int(FAMILY.household_gross_income_monthly * 0.72)  # after-tax
    st.session_state["is_side"] = 0
    st.session_state["is_bonus"] = 0
    st.session_state["is_invest"] = 80  # dividends
    st.session_state["is_other"] = 1450  # Mei's SS
    st.session_state["is_housing"] = 2661  # mortgage P&I + tax + insurance
    st.session_state["is_food"] = 980
    st.session_state["is_transport"] = 729  # car1 gas + car2 lease + charging + auto ins
    st.session_state["is_utilities"] = 285
    st.session_state["is_insurance"] = 410
    st.session_state["is_dining"] = 320
    st.session_state["is_personal"] = 85
    st.session_state["is_savings"] = 800
    st.session_state["is_other_exp"] = 1135  # childcare + activities + clothing + charitable + misc
