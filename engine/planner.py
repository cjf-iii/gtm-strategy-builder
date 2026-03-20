"""
planner.py — GTM Plan Generation Engine

Combines product description, target vertical, budget tier, and timeline
inputs to generate a complete go-to-market plan. Each section of the plan
is generated deterministically from the structured data in verticals.py
and channels.py, ensuring consistent and defensible recommendations.

The planner follows a real-world GTM planning framework:
  1. ICP Definition → Who are we selling to?
  2. Channel Strategy → How do we reach them?
  3. Messaging Framework → What do we say?
  4. Pricing Model → How do we charge?
  5. Launch Timeline → When do we do what?
  6. KPI Dashboard → How do we measure success?
  7. Risk Assessment → What could go wrong?
"""

import os
import sys

# Ensure imports work from any working directory
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from data.verticals import VERTICALS, get_vertical, get_buyer_personas
from data.channels import CHANNELS, get_channels_for_vertical, get_channels_for_budget


# ---------------------------------------------------------------------------
# Budget tier definitions — maps tier labels to dollar ranges and constraints
# ---------------------------------------------------------------------------
BUDGET_TIERS = {
    "Startup": {
        "label": "Startup (<$50K)",
        "min": 0,
        "max": 50000,
        "monthly_range": "$2K-$4K/month",
        "constraints": [
            "Limited headcount — founder-led or 1-person marketing team",
            "Must prioritize channels with fast payback and low minimum spend",
            "Cannot afford dedicated SDR team or enterprise events",
            "Focus on organic and low-cost paid channels",
        ],
        "channel_count": 3,  # Recommend max 3 channels at this tier
    },
    "Growth": {
        "label": "Growth ($50K-$200K)",
        "min": 50000,
        "max": 200000,
        "monthly_range": "$4K-$17K/month",
        "constraints": [
            "Small marketing team (2-5 people) with some specialization",
            "Can invest in paid channels and 1-2 events per year",
            "SDR team possible (1-2 reps) for outbound pipeline",
            "Balance between brand building and demand generation",
        ],
        "channel_count": 5,
    },
    "Enterprise": {
        "label": "Enterprise ($200K+)",
        "min": 200000,
        "max": 1000000,
        "monthly_range": "$17K-$83K/month",
        "constraints": [
            "Full marketing team with channel specialists",
            "Can run multi-channel integrated campaigns",
            "SDR team (3+), event program, ABM platform investment",
            "Strategic investment in brand and category creation",
        ],
        "channel_count": 7,
    },
}

# ---------------------------------------------------------------------------
# Timeline definitions — maps timeline labels to phase structures
# ---------------------------------------------------------------------------
TIMELINES = {
    "3mo": {
        "label": "3 Months (Sprint)",
        "phases": [
            {"name": "Phase 1: Foundation", "weeks": "Weeks 1-4", "focus": "Setup, positioning, initial outreach"},
            {"name": "Phase 2: Activation", "weeks": "Weeks 5-8", "focus": "Launch campaigns, first pipeline"},
            {"name": "Phase 3: Optimize", "weeks": "Weeks 9-12", "focus": "Iterate on what's working, close first deals"},
        ],
    },
    "6mo": {
        "label": "6 Months (Standard)",
        "phases": [
            {"name": "Phase 1: Foundation", "weeks": "Months 1-2", "focus": "Market research, positioning, ICP validation"},
            {"name": "Phase 2: Launch", "weeks": "Month 3", "focus": "Go live with campaigns and outreach"},
            {"name": "Phase 3: Scale", "weeks": "Months 4-5", "focus": "Double down on winning channels, expand pipeline"},
            {"name": "Phase 4: Optimize", "weeks": "Month 6", "focus": "Full-funnel optimization, pipeline-to-revenue conversion"},
        ],
    },
    "12mo": {
        "label": "12 Months (Strategic)",
        "phases": [
            {"name": "Phase 1: Foundation", "weeks": "Months 1-2", "focus": "Deep market research, ICP validation, messaging testing"},
            {"name": "Phase 2: Launch", "weeks": "Months 3-4", "focus": "Go live with initial channels, build brand presence"},
            {"name": "Phase 3: Scale", "weeks": "Months 5-7", "focus": "Expand channel mix, hire SDRs, launch events program"},
            {"name": "Phase 4: Optimize", "weeks": "Months 8-9", "focus": "Optimize CAC, improve conversion rates, refine messaging"},
            {"name": "Phase 5: Expand", "weeks": "Months 10-12", "focus": "Enter adjacent segments, launch partner program, establish category leadership"},
        ],
    },
}


class GTMPlanner:
    """
    Generates complete go-to-market plans from structured inputs.

    The planner is deterministic — given the same inputs, it produces the same
    plan. This makes it reliable for portfolio demonstration and ensures
    recommendations are traceable back to the underlying data.
    """

    def __init__(self, product_description: str, vertical: str,
                 budget_tier: str, timeline: str):
        """
        Initialize the planner with user inputs.

        Parameters:
            product_description: Free-text description of the product/service
            vertical: Key from VERTICALS dict (e.g., "SaaS/Tech")
            budget_tier: "Startup", "Growth", or "Enterprise"
            timeline: "3mo", "6mo", or "12mo"
        """
        self.product_description = product_description
        self.vertical_key = vertical
        self.vertical = get_vertical(vertical)
        self.budget_tier = budget_tier
        self.budget_config = BUDGET_TIERS.get(budget_tier, BUDGET_TIERS["Growth"])
        self.timeline_key = timeline
        self.timeline_config = TIMELINES.get(timeline, TIMELINES["6mo"])

    def generate_plan(self) -> dict:
        """
        Generate the complete GTM plan by calling each section generator.

        Returns:
            Dict with keys for each plan section:
            - icp: Ideal Customer Profile
            - channels: Channel strategy with budget allocation
            - messaging: Messaging framework
            - pricing: Pricing model recommendation
            - timeline: Phased launch timeline
            - kpis: KPI dashboard with target metrics
            - risks: Risk assessment with mitigation strategies
        """
        return {
            "icp": self._generate_icp(),
            "channels": self._generate_channel_strategy(),
            "messaging": self._generate_messaging(),
            "pricing": self._generate_pricing(),
            "timeline": self._generate_timeline(),
            "kpis": self._generate_kpis(),
            "risks": self._generate_risks(),
        }

    def _generate_icp(self) -> dict:
        """
        Generate the Ideal Customer Profile section.

        Combines vertical-specific firmographic data with buyer personas
        to produce a targeted ICP that sales and marketing teams can
        use for account identification and qualification.

        Returns:
            Dict with firmographics, personas, and qualification criteria
        """
        firmographics = self.vertical.get("icp_firmographics", {})
        personas = get_buyer_personas(self.vertical_key)

        # Build qualification criteria based on vertical + budget tier
        # Startup-budget companies should target smaller prospects
        if self.budget_tier == "Startup":
            target_segment = "SMB to lower mid-market"
            headcount_range = "50-500 employees"
        elif self.budget_tier == "Growth":
            target_segment = "Mid-market"
            headcount_range = "200-5,000 employees"
        else:
            target_segment = "Mid-market to Enterprise"
            headcount_range = firmographics.get("company_size", "500-10,000 employees")

        return {
            "target_segment": target_segment,
            "firmographics": {
                "company_size": headcount_range,
                "revenue": firmographics.get("revenue", "Varies"),
                "geography": firmographics.get("geography", "US-based"),
                "tech_maturity": firmographics.get("tech_maturity", "Mid"),
            },
            "buyer_personas": personas,
            "buying_signals": firmographics.get("buying_signals", []),
            "qualification_criteria": [
                f"Company operates in {self.vertical.get('name', 'target')} vertical",
                f"Headcount: {headcount_range}",
                f"Experiencing at least 2 of the following pain points: {', '.join(self.vertical.get('pain_points', [])[:3])}",
                f"Budget cycle aligns: {self.vertical.get('budget_cycle', 'Annual planning')}",
                f"Technical maturity: {firmographics.get('tech_maturity', 'Mid')}",
            ],
        }

    def _generate_channel_strategy(self) -> dict:
        """
        Generate the channel strategy with budget allocation percentages.

        Ranks channels by effectiveness for the target vertical, filters
        by budget tier feasibility, and allocates budget based on
        effectiveness scores normalized to 100%.

        Returns:
            Dict with ranked channels, budget allocations, and rationale
        """
        # Get channels that work for this vertical and budget tier
        vertical_channels = get_channels_for_vertical(self.vertical_key, min_score=4)
        budget_channels = set(get_channels_for_budget(self.budget_tier))

        # Filter to channels that are both effective AND affordable
        viable_channels = [
            ch for ch in vertical_channels
            if ch["key"] in budget_channels
        ]

        # Limit to the recommended number of channels for this budget tier
        max_channels = self.budget_config["channel_count"]
        selected = viable_channels[:max_channels]

        # Calculate budget allocation based on effectiveness scores
        # Higher-scored channels get proportionally more budget
        total_score = sum(ch["score"] for ch in selected) if selected else 1
        allocations = []

        for ch in selected:
            full_channel = CHANNELS.get(ch["key"], {})
            pct = round((ch["score"] / total_score) * 100, 1)
            allocations.append({
                "name": ch["name"],
                "key": ch["key"],
                "category": ch["category"],
                "effectiveness_score": ch["score"],
                "budget_pct": pct,
                "time_to_impact": ch["time_to_impact"],
                "min_budget": ch["min_budget"],
                "best_for": full_channel.get("best_for", ""),
                "risks": full_channel.get("risks", ""),
                "scaling_notes": full_channel.get("scaling_notes", ""),
            })

        return {
            "selected_channels": allocations,
            "total_channels": len(allocations),
            "budget_tier": self.budget_config["label"],
            "monthly_range": self.budget_config["monthly_range"],
            "strategy_rationale": (
                f"For {self.vertical.get('name', 'this vertical')} at the "
                f"{self.budget_tier} budget tier, we recommend focusing on "
                f"{len(allocations)} channels. These were selected based on "
                f"vertical-specific effectiveness scores and budget feasibility. "
                f"The top channel ({allocations[0]['name'] if allocations else 'N/A'}) "
                f"receives the highest allocation because it scores "
                f"{allocations[0]['effectiveness_score']}/10 for this vertical."
            ) if allocations else "No viable channels found for this combination.",
        }

    def _generate_messaging(self) -> dict:
        """
        Generate the messaging framework section.

        Creates positioning, value propositions, and competitive
        differentiation tailored to the vertical's pain points,
        buyer personas, and competitive landscape.

        Returns:
            Dict with positioning statement, value props, and competitive angles
        """
        pain_points = self.vertical.get("pain_points", [])
        personas = get_buyer_personas(self.vertical_key)
        competitive = self.vertical.get("competitive_landscape", "Various competitors")

        # Build positioning statement from product description + vertical pain
        positioning = (
            f"For {self.vertical.get('name', 'industry')} companies struggling with "
            f"{pain_points[0].lower() if pain_points else 'key challenges'}, "
            f"our solution provides a modern approach to solving these problems. "
            f"Unlike {competitive.split('.')[0].lower()}, "
            f"we offer a purpose-built solution designed specifically for the "
            f"unique needs of this vertical."
        )

        # Generate value propositions mapped to buyer personas
        value_props = []
        for i, persona in enumerate(personas[:3]):
            value_props.append({
                "persona": persona["title"],
                "pain_addressed": persona["pain"],
                "value_statement": (
                    f"For the {persona['title']}: We directly address "
                    f"{persona['pain'].lower()} by providing measurable improvements "
                    f"in the metrics that matter most to this role."
                ),
                "proof_point": (
                    f"Quantifiable impact on "
                    f"{self.vertical.get('key_metrics', ['key outcomes'])[i % len(self.vertical.get('key_metrics', ['key outcomes']))]}"
                ),
            })

        # Competitive differentiation angles
        differentiation = [
            {
                "angle": "Vertical Expertise",
                "message": (
                    f"Purpose-built for {self.vertical.get('name', 'this vertical')} — "
                    f"not a horizontal platform trying to serve every industry."
                ),
            },
            {
                "angle": "Time to Value",
                "message": (
                    f"Go live in weeks, not months. Designed for the "
                    f"{self.vertical.get('icp_firmographics', {}).get('tech_maturity', 'typical')} "
                    f"tech maturity of {self.vertical.get('name', 'this')} organizations."
                ),
            },
            {
                "angle": "ROI Focus",
                "message": (
                    f"Every feature tied to the metrics that matter: "
                    f"{', '.join(self.vertical.get('key_metrics', ['revenue', 'efficiency'])[:3])}."
                ),
            },
        ]

        return {
            "positioning": positioning,
            "value_propositions": value_props,
            "differentiation": differentiation,
            "elevator_pitch": (
                f"We help {self.vertical.get('name', 'companies')} companies "
                f"solve {pain_points[0].lower() if pain_points else 'their biggest challenges'} "
                f"— delivering measurable results in "
                f"{self.vertical.get('key_metrics', ['key areas'])[0].lower() if self.vertical.get('key_metrics') else 'outcomes that matter'}."
            ),
        }

    def _generate_pricing(self) -> dict:
        """
        Generate pricing model recommendation.

        Recommends freemium, enterprise, or usage-based pricing based on
        the vertical's buying behavior, deal size expectations, and
        the budget tier (which proxies the seller's own stage).

        Returns:
            Dict with recommended model, reasoning, and implementation notes
        """
        tech_maturity = self.vertical.get("icp_firmographics", {}).get("tech_maturity", "Mid")
        avg_cycle = self.vertical.get("avg_deal_cycle", "90-120 days")

        # Decision logic for pricing model recommendation
        # Freemium works best for high-tech-maturity verticals with PLG potential
        # Enterprise pricing works for low-maturity, high-touch verticals
        # Usage-based is the middle ground
        if "High" in tech_maturity and self.budget_tier in ["Startup", "Growth"]:
            model = "Freemium with Self-Serve Upgrade"
            reasoning = (
                f"{self.vertical.get('name', 'This vertical')} buyers have "
                f"{tech_maturity.lower()} tech maturity — they're comfortable "
                f"self-evaluating products. A freemium tier reduces friction, "
                f"enables product-led growth, and lowers CAC. "
                f"At the {self.budget_tier} budget tier, you need efficient "
                f"acquisition — letting the product sell itself is the fastest path."
            )
            tiers = [
                {"name": "Free", "price": "$0/month", "features": "Core functionality, limited usage, community support"},
                {"name": "Pro", "price": "$49-199/month", "features": "Full features, higher limits, email support"},
                {"name": "Enterprise", "price": "Custom pricing", "features": "Unlimited usage, dedicated support, custom integrations, SLA"},
            ]
        elif "Low" in tech_maturity or self.budget_tier == "Enterprise":
            model = "Enterprise Sales-Led Pricing"
            reasoning = (
                f"{self.vertical.get('name', 'This vertical')} has "
                f"{tech_maturity.lower()} tech maturity and typically requires "
                f"high-touch sales engagement. The avg deal cycle is {avg_cycle}, "
                f"which supports a consultative sales model. "
                f"Custom pricing lets you capture maximum value from each deal "
                f"and tailor packaging to specific buyer needs."
            )
            tiers = [
                {"name": "Standard", "price": "$1,000-5,000/month", "features": "Core platform, standard integrations, business hours support"},
                {"name": "Professional", "price": "$5,000-15,000/month", "features": "Advanced features, premium integrations, dedicated CSM"},
                {"name": "Enterprise", "price": "Custom ($15K+/month)", "features": "Full platform, custom development, white-glove onboarding, SLA"},
            ]
        else:
            model = "Usage-Based with Platform Fee"
            reasoning = (
                f"{self.vertical.get('name', 'This vertical')} buyers "
                f"value transparency and alignment between cost and value received. "
                f"A usage-based model with a platform fee provides predictable "
                f"base revenue while scaling with customer success. "
                f"This works well at the {self.budget_tier} stage because it "
                f"lowers the initial commitment barrier while capturing upside."
            )
            tiers = [
                {"name": "Starter", "price": "$500/mo + usage", "features": "Platform access, basic features, usage-based billing above threshold"},
                {"name": "Growth", "price": "$2,000/mo + usage", "features": "Full features, higher included usage, priority support"},
                {"name": "Enterprise", "price": "Custom platform fee + volume pricing", "features": "Unlimited base, volume discounts, dedicated support, SLA"},
            ]

        return {
            "recommended_model": model,
            "reasoning": reasoning,
            "tiers": tiers,
            "implementation_notes": [
                "Start with annual contracts to improve cash flow and reduce churn.",
                "Offer a 15-20% annual prepay discount to incentivize longer commitments.",
                f"Align pricing to the metrics buyers care about: {', '.join(self.vertical.get('key_metrics', ['value delivered'])[:2])}.",
                "Build a pricing page that makes the comparison between tiers obvious.",
                "Review pricing quarterly — adjust based on competitive intel and win/loss data.",
            ],
        }

    def _generate_timeline(self) -> dict:
        """
        Generate the phased launch timeline with milestones.

        Combines the timeline template with vertical-specific activities
        and channel-specific ramp-up schedules. Each phase includes
        specific deliverables and success criteria.

        Returns:
            Dict with phases, milestones, and a Gantt-style table
        """
        phases = self.timeline_config["phases"]
        channel_strategy = self._generate_channel_strategy()
        selected_channels = channel_strategy["selected_channels"]

        # Build detailed milestones for each phase
        detailed_phases = []
        for i, phase in enumerate(phases):
            milestones = []

            if i == 0:  # Foundation phase — always first
                milestones = [
                    "Finalize ICP and buyer persona documentation",
                    "Complete competitive analysis and battle cards",
                    "Develop core messaging and positioning framework",
                    "Build website/landing pages with vertical-specific messaging",
                    f"Set up initial channels: {', '.join(ch['name'] for ch in selected_channels[:2])}",
                    "Configure CRM and marketing automation workflows",
                    "Create initial content assets (case studies, one-pagers, demos)",
                ]
            elif i == 1:  # Launch/Activation phase
                milestones = [
                    f"Launch campaigns on {', '.join(ch['name'] for ch in selected_channels[:3])}",
                    "Begin outbound prospecting to top 50 target accounts",
                    "Publish first 3-5 content pieces (blog posts, guides, or videos)",
                    "Attend or host first industry event or webinar",
                    "Start tracking pipeline metrics and attribution",
                    f"Target: Generate first {10 if self.budget_tier == 'Startup' else 25} qualified leads",
                ]
            elif i == 2:  # Scale phase
                milestones = [
                    "Double down on top-performing channels (reallocate budget from underperformers)",
                    "Expand outbound to top 100 target accounts",
                    f"Launch additional channels: {', '.join(ch['name'] for ch in selected_channels[2:4]) if len(selected_channels) > 2 else 'based on performance data'}",
                    "Develop customer case study from first closed deals",
                    "Implement lead scoring and automated nurture sequences",
                    f"Target: {20 if self.budget_tier == 'Startup' else 50}+ qualified pipeline opportunities",
                ]
            elif i == 3:  # Optimize phase
                milestones = [
                    "Full-funnel conversion rate optimization",
                    "Refine ICP based on closed-won deal analysis",
                    "Launch customer referral program",
                    "A/B test messaging variations across channels",
                    "Build and present pipeline-to-revenue analysis to leadership",
                    "Set targets for next quarter based on validated benchmarks",
                ]
            else:  # Expand phase (12-month plans only)
                milestones = [
                    "Explore adjacent vertical segments for expansion",
                    "Launch formal partner/channel program",
                    "Invest in brand and category creation content",
                    "Build a customer advisory board (5-10 strategic customers)",
                    "Evaluate and pitch for industry awards and analyst coverage",
                    "Plan for next fiscal year with validated GTM playbook",
                ]

            detailed_phases.append({
                "name": phase["name"],
                "timing": phase["weeks"],
                "focus": phase["focus"],
                "milestones": milestones,
            })

        # Build Gantt-style table data for display
        gantt_rows = []
        for phase in detailed_phases:
            gantt_rows.append({
                "Phase": phase["name"],
                "Timing": phase["timing"],
                "Focus": phase["focus"],
                "Key Deliverable": phase["milestones"][0] if phase["milestones"] else "",
            })

        return {
            "timeline_label": self.timeline_config["label"],
            "phases": detailed_phases,
            "gantt_table": gantt_rows,
        }

    def _generate_kpis(self) -> dict:
        """
        Generate the KPI dashboard with target metrics by phase.

        Targets are calibrated based on budget tier (higher investment =
        higher expected output) and timeline (longer timeline = higher
        cumulative targets).

        Returns:
            Dict with KPI definitions and phase-specific targets
        """
        # Base targets scaled by budget tier
        tier_multiplier = {"Startup": 1, "Growth": 2.5, "Enterprise": 5}
        mult = tier_multiplier.get(self.budget_tier, 1)

        # Phase count determines how targets accumulate
        num_phases = len(self.timeline_config["phases"])

        kpis = {
            "pipeline_metrics": [
                {
                    "metric": "Marketing Qualified Leads (MQLs)",
                    "definition": "Leads that match ICP criteria and have engaged with marketing content",
                    "phase_targets": [
                        f"Phase {i+1}: {int(15 * mult * (i+1) / num_phases * 2)}/month"
                        for i in range(num_phases)
                    ],
                },
                {
                    "metric": "Sales Qualified Leads (SQLs)",
                    "definition": "MQLs that have been accepted by sales after qualification call",
                    "phase_targets": [
                        f"Phase {i+1}: {int(5 * mult * (i+1) / num_phases * 2)}/month"
                        for i in range(num_phases)
                    ],
                },
                {
                    "metric": "Pipeline Value",
                    "definition": "Total dollar value of active opportunities in the pipeline",
                    "phase_targets": [
                        f"Phase {i+1}: ${int(50000 * mult * (i+1) / num_phases * 2):,}"
                        for i in range(num_phases)
                    ],
                },
            ],
            "efficiency_metrics": [
                {
                    "metric": "Customer Acquisition Cost (CAC)",
                    "definition": "Total sales + marketing spend divided by new customers acquired",
                    "target": f"< ${int(5000 / mult * 2):,} by end of plan",
                },
                {
                    "metric": "MQL-to-SQL Conversion Rate",
                    "definition": "Percentage of MQLs that convert to sales-accepted opportunities",
                    "target": "25-35% (industry benchmark: 20-30%)",
                },
                {
                    "metric": "SQL-to-Close Rate",
                    "definition": "Percentage of SQLs that convert to closed-won deals",
                    "target": "20-30% (depends on deal complexity)",
                },
                {
                    "metric": "Average Sales Cycle",
                    "definition": "Days from SQL creation to closed-won",
                    "target": f"< {self.vertical.get('avg_deal_cycle', '90-120 days').split('-')[0].strip()} days",
                },
            ],
            "revenue_metrics": [
                {
                    "metric": "Monthly Recurring Revenue (MRR)",
                    "definition": "Total monthly revenue from recurring contracts",
                    "phase_targets": [
                        f"Phase {i+1}: ${int(10000 * mult * (i+1) / num_phases * 1.5):,}/month"
                        for i in range(num_phases)
                    ],
                },
                {
                    "metric": "LTV:CAC Ratio",
                    "definition": "Customer lifetime value divided by acquisition cost",
                    "target": "> 3:1 (healthy), > 5:1 (excellent)",
                },
            ],
        }

        return kpis

    def _generate_risks(self) -> dict:
        """
        Generate the risk assessment with top 3 risks and mitigations.

        Risks are derived from the vertical's competitive landscape,
        the budget constraints, and common GTM execution failures.
        Each risk includes probability, impact, and a mitigation plan.

        Returns:
            Dict with ranked risks, each including severity and mitigation
        """
        competitive = self.vertical.get("competitive_landscape", "Established players")
        regulatory = self.vertical.get("regulatory_notes", "Standard compliance requirements")
        pain_points = self.vertical.get("pain_points", [])

        risks = [
            {
                "risk": "Competitive Response",
                "description": (
                    f"Established players ({competitive.split('.')[0]}) may respond "
                    f"aggressively with price cuts, feature releases, or lock-in tactics "
                    f"when they see a new entrant gaining traction."
                ),
                "probability": "High",
                "impact": "High",
                "mitigation": (
                    "Focus on a specific niche within the vertical where incumbents "
                    "are weakest. Build switching cost through integrations and "
                    "customer success. Win on speed and service, not price."
                ),
            },
            {
                "risk": "Slower-Than-Expected Pipeline Generation",
                "description": (
                    f"The {self.vertical.get('avg_deal_cycle', 'typical')} sales cycle "
                    f"means pipeline generated in Month 1 won't convert to revenue until "
                    f"Month 4-6+. At the {self.budget_tier} budget level, runway pressure "
                    f"may create urgency that doesn't match market timing."
                ),
                "probability": "Medium",
                "impact": "High",
                "mitigation": (
                    "Set realistic expectations with leadership. Build a financial model "
                    "that accounts for the sales cycle. Focus early efforts on quick-win "
                    "opportunities (expansion within existing customers, warm intros, "
                    "referrals) while building the long-term pipeline engine."
                ),
            },
            {
                "risk": "Regulatory or Compliance Barriers",
                "description": (
                    f"This vertical has specific compliance requirements: {regulatory}. "
                    f"These can delay deals by 30-90 days and require product investments "
                    f"that weren't planned in the initial budget."
                ),
                "probability": "Medium",
                "impact": "Medium",
                "mitigation": (
                    "Invest early in compliance certifications and documentation. "
                    "Build a compliance FAQ and security questionnaire template. "
                    "Partner with a compliance consultant if needed. Factor compliance "
                    "review time into the sales cycle forecast."
                ),
            },
        ]

        # Add a budget-specific risk if at the Startup tier
        if self.budget_tier == "Startup":
            risks.append({
                "risk": "Budget Exhaustion Before Product-Market Fit",
                "description": (
                    "At the Startup budget level, there's limited room for experimentation. "
                    "If the initial channel strategy doesn't generate pipeline within 60-90 days, "
                    "the budget may be exhausted before finding what works."
                ),
                "probability": "Medium",
                "impact": "Critical",
                "mitigation": (
                    "Set strict weekly spend limits. Run small experiments on each channel "
                    "before committing full budget. Kill underperforming channels within "
                    "30 days. Have a contingency plan (organic-only fallback) if paid "
                    "channels don't convert."
                ),
            })

        return {
            "risks": risks[:4],  # Cap at 4 risks
            "overall_risk_level": "Medium-High" if self.budget_tier == "Startup" else "Medium",
        }
