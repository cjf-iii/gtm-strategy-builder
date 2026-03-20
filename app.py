"""
app.py — GTM Strategy Builder — Streamlit Application

Generates complete go-to-market plans for new vertical market entries.
Users input their product description, target vertical, budget tier,
and timeline — the tool outputs a comprehensive GTM plan with 7 sections:

  1. ICP Definition — who to sell to
  2. Channel Strategy — how to reach them (with budget allocation %)
  3. Messaging Framework — what to say
  4. Pricing Model — how to charge
  5. Launch Timeline — when to do what
  6. KPI Dashboard — how to measure success
  7. Risk Assessment — what could go wrong

Built for media sales leaders planning vertical expansion or product launches.
"""

import os
import sys

# ---------------------------------------------------------------------------
# Ensure imports work regardless of how Streamlit launches the script.
# Add the project root to sys.path so engine/ and data/ are importable.
# ---------------------------------------------------------------------------
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import streamlit as st
from data.verticals import VERTICALS, get_vertical_names
from data.channels import CHANNELS
from engine.planner import GTMPlanner, BUDGET_TIERS, TIMELINES

# ---------------------------------------------------------------------------
# Page configuration — must be the first Streamlit command
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="GTM Strategy Builder",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Custom CSS — professional styling for the plan output
# ---------------------------------------------------------------------------
st.markdown("""
<style>
    /* Section headers */
    .section-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 12px 20px;
        border-radius: 8px;
        margin: 20px 0 12px 0;
        font-size: 1.2em;
        font-weight: 600;
    }
    /* Info cards */
    .info-card {
        background-color: #f8f9fa;
        border: 1px solid #e9ecef;
        border-radius: 8px;
        padding: 16px;
        margin: 8px 0;
    }
    /* Risk badges */
    .risk-high {
        background-color: #fee2e2;
        border-left: 4px solid #ef4444;
        padding: 12px 16px;
        border-radius: 0 8px 8px 0;
        margin: 8px 0;
    }
    .risk-medium {
        background-color: #fef3c7;
        border-left: 4px solid #f59e0b;
        padding: 12px 16px;
        border-radius: 0 8px 8px 0;
        margin: 8px 0;
    }
    /* Metric cards */
    div[data-testid="metric-container"] {
        background-color: #f8f9fa;
        border: 1px solid #e9ecef;
        border-radius: 8px;
        padding: 12px 16px;
    }
    /* Value prop cards */
    .value-prop {
        background-color: #f0f7ff;
        border-left: 4px solid #3b82f6;
        padding: 12px 16px;
        border-radius: 0 8px 8px 0;
        margin: 8px 0;
    }
    /* Pricing tier cards */
    .pricing-tier {
        background-color: #f0fdf4;
        border: 1px solid #bbf7d0;
        border-radius: 8px;
        padding: 16px;
        margin: 8px 0;
        text-align: center;
    }
    /* Phase cards for timeline */
    .phase-card {
        background-color: #faf5ff;
        border-left: 4px solid #8b5cf6;
        padding: 12px 16px;
        border-radius: 0 8px 8px 0;
        margin: 8px 0;
    }
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Sidebar — Input configuration panel
# ---------------------------------------------------------------------------
st.sidebar.title("🚀 GTM Strategy Builder")
st.sidebar.markdown("---")
st.sidebar.markdown("**Configure Your GTM Plan**")

# Product description input — free text for the user's product/service
product_description = st.sidebar.text_area(
    "Product Description",
    height=120,
    placeholder=(
        "Example: AI-powered audience analytics platform that helps "
        "media companies understand cross-platform viewership and "
        "optimize ad inventory pricing in real time."
    ),
    help="Describe your product or service in 2-3 sentences. This shapes the messaging framework."
)

# Target vertical — dropdown populated from verticals.py
vertical = st.sidebar.selectbox(
    "Target Vertical",
    options=get_vertical_names(),
    help="The industry vertical you're targeting for this GTM plan"
)

# Budget tier — three tiers with dollar ranges
budget_tier = st.sidebar.selectbox(
    "Budget Tier",
    options=list(BUDGET_TIERS.keys()),
    format_func=lambda x: BUDGET_TIERS[x]["label"],
    help="Your total GTM budget for this vertical entry"
)

# Timeline — how long you have to execute
timeline = st.sidebar.selectbox(
    "Timeline",
    options=list(TIMELINES.keys()),
    format_func=lambda x: TIMELINES[x]["label"],
    help="How much time you have to execute the GTM plan"
)

st.sidebar.markdown("---")

# Generate button — primary CTA
generate_plan = st.sidebar.button(
    "📋 Generate GTM Plan",
    type="primary",
    use_container_width=True,
)

# Show vertical summary in sidebar for context
if vertical:
    v_data = VERTICALS.get(vertical, {})
    st.sidebar.markdown("---")
    st.sidebar.markdown(f"**{v_data.get('name', vertical)}**")
    st.sidebar.caption(v_data.get("description", ""))
    st.sidebar.caption(f"Market Size: {v_data.get('market_size', 'N/A')}")
    st.sidebar.caption(f"Avg Deal Cycle: {v_data.get('avg_deal_cycle', 'N/A')}")


# ---------------------------------------------------------------------------
# Main content area — shows either the landing page or the generated plan
# ---------------------------------------------------------------------------

if not generate_plan:
    # Landing page — shown before the user clicks Generate
    st.title("🚀 GTM Strategy Builder")
    st.markdown(
        "Generate a complete go-to-market plan for any vertical in minutes. "
        "Configure your inputs in the sidebar and click **Generate GTM Plan**."
    )

    st.markdown("---")

    # Show what the tool generates
    st.subheader("What You'll Get")

    overview_cols = st.columns(4)
    with overview_cols[0]:
        st.markdown("**🎯 ICP Definition**")
        st.caption("Firmographics, buyer personas, qualification criteria, and buying signals for your target vertical.")

    with overview_cols[1]:
        st.markdown("**📢 Channel Strategy**")
        st.caption("Ranked channels with budget allocation percentages, effectiveness scores, and scaling notes.")

    with overview_cols[2]:
        st.markdown("**💬 Messaging Framework**")
        st.caption("Positioning, persona-specific value props, competitive differentiation, and elevator pitch.")

    with overview_cols[3]:
        st.markdown("**💰 Pricing Model**")
        st.caption("Recommended pricing model (freemium/enterprise/usage-based) with tier definitions and reasoning.")

    overview_cols2 = st.columns(3)
    with overview_cols2[0]:
        st.markdown("**📅 Launch Timeline**")
        st.caption("Phased milestones with specific deliverables for each stage of the GTM execution.")

    with overview_cols2[1]:
        st.markdown("**📊 KPI Dashboard**")
        st.caption("Target metrics by phase: MQLs, SQLs, pipeline value, CAC, conversion rates, MRR.")

    with overview_cols2[2]:
        st.markdown("**⚠️ Risk Assessment**")
        st.caption("Top risks with probability, impact, and mitigation strategies specific to your vertical.")

    st.markdown("---")

    # Show available verticals as a preview
    st.subheader("Supported Verticals")
    vert_cols = st.columns(4)
    for i, (key, v) in enumerate(VERTICALS.items()):
        with vert_cols[i % 4]:
            st.markdown(f"**{v['name']}**")
            st.caption(v["description"][:80] + "...")

else:
    # ---------------------------------------------------------------------------
    # GENERATED PLAN — This is the main output when the user clicks Generate
    # ---------------------------------------------------------------------------

    if not product_description.strip():
        st.warning("Please enter a product description in the sidebar to generate a plan.")
        st.stop()

    # Initialize the planner and generate the full GTM plan
    planner = GTMPlanner(
        product_description=product_description,
        vertical=vertical,
        budget_tier=budget_tier,
        timeline=timeline,
    )
    plan = planner.generate_plan()

    # Plan header with summary
    v_data = VERTICALS.get(vertical, {})
    st.title(f"GTM Plan: {v_data.get('name', vertical)}")
    st.markdown(
        f"**Product:** {product_description[:150]}{'...' if len(product_description) > 150 else ''}  \n"
        f"**Vertical:** {v_data.get('name', vertical)} | "
        f"**Budget:** {BUDGET_TIERS[budget_tier]['label']} | "
        f"**Timeline:** {TIMELINES[timeline]['label']}"
    )

    st.markdown("---")

    # ===================================================================
    # SECTION 1: ICP Definition
    # ===================================================================
    st.markdown('<div class="section-header">1. Ideal Customer Profile (ICP)</div>', unsafe_allow_html=True)

    icp = plan["icp"]

    # Firmographics in columns
    st.subheader("Firmographics")
    firm_cols = st.columns(4)
    with firm_cols[0]:
        st.metric("Target Segment", icp["target_segment"])
    with firm_cols[1]:
        st.metric("Company Size", icp["firmographics"]["company_size"])
    with firm_cols[2]:
        st.metric("Revenue Range", icp["firmographics"]["revenue"])
    with firm_cols[3]:
        st.metric("Geography", icp["firmographics"]["geography"])

    # Buyer Personas
    st.subheader("Buyer Personas")
    for persona in icp["buyer_personas"]:
        with st.expander(f"**{persona['title']}** — {persona['role']}", expanded=True):
            st.markdown(f"**Role:** {persona['role']}")
            st.markdown(f"**Key Pain Point:** {persona['pain']}")
            st.markdown(f"**Influence Level:** {persona['influence']}")

    # Buying Signals
    st.subheader("Buying Signals to Watch For")
    for signal in icp["buying_signals"]:
        st.markdown(f"- 🔔 {signal}")

    # Qualification Criteria
    st.subheader("Qualification Criteria")
    for criterion in icp["qualification_criteria"]:
        st.markdown(f"- ✅ {criterion}")

    st.markdown("---")

    # ===================================================================
    # SECTION 2: Channel Strategy
    # ===================================================================
    st.markdown('<div class="section-header">2. Channel Strategy</div>', unsafe_allow_html=True)

    channels = plan["channels"]

    st.markdown(f"**Strategy:** {channels['strategy_rationale']}")
    st.markdown(f"**Budget Range:** {channels['monthly_range']} | **Active Channels:** {channels['total_channels']}")

    # Channel allocation table
    st.subheader("Channel Allocation")

    for ch in channels["selected_channels"]:
        # Create a visual bar showing the allocation percentage
        col_name, col_score, col_budget, col_time = st.columns([3, 1, 1, 2])
        with col_name:
            st.markdown(f"**{ch['name']}** ({ch['category']})")
            st.caption(ch["best_for"])
        with col_score:
            st.metric("Effectiveness", f"{ch['effectiveness_score']}/10")
        with col_budget:
            st.metric("Budget", f"{ch['budget_pct']}%")
        with col_time:
            st.metric("Time to Impact", ch["time_to_impact"].split(",")[0])

        # Progress bar showing budget allocation visually
        st.progress(ch["budget_pct"] / 100)
        st.caption(f"Scaling: {ch['scaling_notes']}")
        st.markdown("---")

    st.markdown("---")

    # ===================================================================
    # SECTION 3: Messaging Framework
    # ===================================================================
    st.markdown('<div class="section-header">3. Messaging Framework</div>', unsafe_allow_html=True)

    messaging = plan["messaging"]

    # Positioning statement
    st.subheader("Positioning Statement")
    st.info(messaging["positioning"])

    # Elevator pitch
    st.subheader("Elevator Pitch")
    st.success(messaging["elevator_pitch"])

    # Value propositions by persona
    st.subheader("Value Propositions by Persona")
    for vp in messaging["value_propositions"]:
        st.markdown(f"""
        <div class="value-prop">
            <strong>{vp['persona']}</strong><br>
            <em>Pain addressed:</em> {vp['pain_addressed']}<br>
            <em>Value:</em> {vp['value_statement']}<br>
            <em>Proof point:</em> {vp['proof_point']}
        </div>
        """, unsafe_allow_html=True)

    # Competitive differentiation
    st.subheader("Competitive Differentiation")
    diff_cols = st.columns(len(messaging["differentiation"]))
    for i, diff in enumerate(messaging["differentiation"]):
        with diff_cols[i]:
            st.markdown(f"**{diff['angle']}**")
            st.caption(diff["message"])

    st.markdown("---")

    # ===================================================================
    # SECTION 4: Pricing Model
    # ===================================================================
    st.markdown('<div class="section-header">4. Pricing Model Recommendation</div>', unsafe_allow_html=True)

    pricing = plan["pricing"]

    st.subheader(f"Recommended: {pricing['recommended_model']}")
    st.markdown(pricing["reasoning"])

    # Pricing tiers
    st.subheader("Pricing Tiers")
    tier_cols = st.columns(len(pricing["tiers"]))
    for i, tier in enumerate(pricing["tiers"]):
        with tier_cols[i]:
            st.markdown(f"""
            <div class="pricing-tier">
                <h4>{tier['name']}</h4>
                <h3>{tier['price']}</h3>
                <p style="font-size: 0.85em; color: #6b7280;">{tier['features']}</p>
            </div>
            """, unsafe_allow_html=True)

    # Implementation notes
    st.subheader("Pricing Implementation Notes")
    for note in pricing["implementation_notes"]:
        st.markdown(f"- {note}")

    st.markdown("---")

    # ===================================================================
    # SECTION 5: Launch Timeline
    # ===================================================================
    st.markdown('<div class="section-header">5. Launch Timeline</div>', unsafe_allow_html=True)

    timeline_data = plan["timeline"]

    st.subheader(f"Plan Duration: {timeline_data['timeline_label']}")

    # Gantt-style table overview
    st.markdown("**Phase Overview**")
    import pandas as pd
    gantt_df = pd.DataFrame(timeline_data["gantt_table"])
    st.dataframe(gantt_df, use_container_width=True, hide_index=True)

    # Detailed phase milestones
    st.subheader("Detailed Milestones")
    for phase in timeline_data["phases"]:
        st.markdown(f"""
        <div class="phase-card">
            <strong>{phase['name']}</strong> — {phase['timing']}<br>
            <em>{phase['focus']}</em>
        </div>
        """, unsafe_allow_html=True)
        for milestone in phase["milestones"]:
            st.markdown(f"  - {milestone}")
        st.markdown("")

    st.markdown("---")

    # ===================================================================
    # SECTION 6: KPI Dashboard
    # ===================================================================
    st.markdown('<div class="section-header">6. KPI Dashboard</div>', unsafe_allow_html=True)

    kpis = plan["kpis"]

    # Pipeline metrics
    st.subheader("Pipeline Metrics")
    for kpi in kpis["pipeline_metrics"]:
        with st.expander(f"**{kpi['metric']}**", expanded=True):
            st.caption(kpi["definition"])
            for target in kpi["phase_targets"]:
                st.markdown(f"- {target}")

    # Efficiency metrics
    st.subheader("Efficiency Metrics")
    eff_cols = st.columns(2)
    for i, kpi in enumerate(kpis["efficiency_metrics"]):
        with eff_cols[i % 2]:
            st.markdown(f"**{kpi['metric']}**")
            st.caption(kpi["definition"])
            st.markdown(f"Target: **{kpi['target']}**")
            st.markdown("")

    # Revenue metrics
    st.subheader("Revenue Metrics")
    for kpi in kpis["revenue_metrics"]:
        if "phase_targets" in kpi:
            with st.expander(f"**{kpi['metric']}**", expanded=True):
                st.caption(kpi["definition"])
                for target in kpi["phase_targets"]:
                    st.markdown(f"- {target}")
        else:
            st.markdown(f"**{kpi['metric']}:** {kpi['target']}")
            st.caption(kpi["definition"])

    st.markdown("---")

    # ===================================================================
    # SECTION 7: Risk Assessment
    # ===================================================================
    st.markdown('<div class="section-header">7. Risk Assessment</div>', unsafe_allow_html=True)

    risks = plan["risks"]

    st.markdown(f"**Overall Risk Level:** {risks['overall_risk_level']}")

    for risk in risks["risks"]:
        # Color-code by probability/impact
        risk_class = "risk-high" if risk["impact"] in ["High", "Critical"] else "risk-medium"
        st.markdown(f"""
        <div class="{risk_class}">
            <strong>{risk['risk']}</strong><br>
            <em>Probability: {risk['probability']} | Impact: {risk['impact']}</em><br>
            <p>{risk['description']}</p>
            <strong>Mitigation:</strong> {risk['mitigation']}
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # ===================================================================
    # EXPORT — Download the full plan as text
    # ===================================================================
    st.subheader("📥 Export Plan")

    # Build a comprehensive text export of the entire plan
    export_text = f"GTM STRATEGY PLAN — {v_data.get('name', vertical)}\n"
    export_text += "=" * 70 + "\n\n"
    export_text += f"Product: {product_description}\n"
    export_text += f"Vertical: {v_data.get('name', vertical)}\n"
    export_text += f"Budget: {BUDGET_TIERS[budget_tier]['label']}\n"
    export_text += f"Timeline: {TIMELINES[timeline]['label']}\n"
    export_text += "\n"

    # ICP section
    export_text += "1. IDEAL CUSTOMER PROFILE\n" + "-" * 40 + "\n"
    export_text += f"Target Segment: {icp['target_segment']}\n"
    export_text += f"Company Size: {icp['firmographics']['company_size']}\n"
    export_text += f"Revenue: {icp['firmographics']['revenue']}\n"
    export_text += f"Geography: {icp['firmographics']['geography']}\n\n"
    export_text += "Buyer Personas:\n"
    for p in icp["buyer_personas"]:
        export_text += f"  - {p['title']}: {p['role']}\n"
        export_text += f"    Pain: {p['pain']}\n"
    export_text += "\n"

    # Channel strategy section
    export_text += "2. CHANNEL STRATEGY\n" + "-" * 40 + "\n"
    export_text += f"Budget Range: {channels['monthly_range']}\n"
    export_text += f"Active Channels: {channels['total_channels']}\n\n"
    for ch in channels["selected_channels"]:
        export_text += f"  {ch['name']} — {ch['budget_pct']}% allocation (Score: {ch['effectiveness_score']}/10)\n"
        export_text += f"    Time to Impact: {ch['time_to_impact']}\n"
        export_text += f"    Best For: {ch['best_for']}\n\n"

    # Messaging section
    export_text += "3. MESSAGING FRAMEWORK\n" + "-" * 40 + "\n"
    export_text += f"Positioning: {messaging['positioning']}\n\n"
    export_text += f"Elevator Pitch: {messaging['elevator_pitch']}\n\n"
    for vp in messaging["value_propositions"]:
        export_text += f"  {vp['persona']}: {vp['value_statement']}\n"
    export_text += "\n"

    # Pricing section
    export_text += "4. PRICING MODEL\n" + "-" * 40 + "\n"
    export_text += f"Recommended: {pricing['recommended_model']}\n"
    export_text += f"Reasoning: {pricing['reasoning']}\n\n"
    for tier in pricing["tiers"]:
        export_text += f"  {tier['name']}: {tier['price']} — {tier['features']}\n"
    export_text += "\n"

    # Timeline section
    export_text += "5. LAUNCH TIMELINE\n" + "-" * 40 + "\n"
    for phase in timeline_data["phases"]:
        export_text += f"\n  {phase['name']} ({phase['timing']})\n"
        export_text += f"  Focus: {phase['focus']}\n"
        for m in phase["milestones"]:
            export_text += f"    - {m}\n"
    export_text += "\n"

    # KPI section
    export_text += "6. KPI DASHBOARD\n" + "-" * 40 + "\n"
    for kpi in kpis["pipeline_metrics"]:
        export_text += f"  {kpi['metric']}: {', '.join(kpi['phase_targets'])}\n"
    for kpi in kpis["efficiency_metrics"]:
        export_text += f"  {kpi['metric']}: {kpi['target']}\n"
    export_text += "\n"

    # Risk section
    export_text += "7. RISK ASSESSMENT\n" + "-" * 40 + "\n"
    export_text += f"Overall Risk Level: {risks['overall_risk_level']}\n\n"
    for risk in risks["risks"]:
        export_text += f"  {risk['risk']} (Prob: {risk['probability']}, Impact: {risk['impact']})\n"
        export_text += f"  Description: {risk['description']}\n"
        export_text += f"  Mitigation: {risk['mitigation']}\n\n"

    st.download_button(
        label="Download Full GTM Plan (.txt)",
        data=export_text,
        file_name=f"gtm_plan_{vertical.lower().replace('/', '_')}_{budget_tier.lower()}.txt",
        mime="text/plain",
        use_container_width=True,
    )
