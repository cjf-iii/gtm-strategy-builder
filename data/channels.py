"""
channels.py — Go-To-Market Channel Definitions for GTM Strategy Builder

Each channel includes effectiveness ratings per vertical, budget
requirements, time-to-impact, and scaling characteristics. This data
drives the channel strategy section of GTM plans by matching the right
channels to each vertical + budget + timeline combination.

Channels are rated on a 1-10 effectiveness scale per vertical, where:
  10 = best-in-class channel for this vertical (dominant)
   7 = strong performer, worth significant investment
   5 = average — use if budget allows
   3 = below average — niche use cases only
   1 = poor fit for this vertical
"""

# ---------------------------------------------------------------------------
# CHANNELS — each entry is a complete channel definition with vertical ratings
#
# Structure:
#   name: Display name
#   category: Channel category (Paid, Organic, Events, Partner, etc.)
#   description: What this channel is and how it works
#   effectiveness: Dict mapping vertical names to 1-10 scores
#   budget_tier_fit: Which budget tiers this channel works for
#   time_to_impact: How quickly this channel produces measurable results
#   min_budget: Minimum viable monthly spend to see results
#   scaling_notes: How this channel scales (linear, logarithmic, capped)
#   best_for: What this channel excels at (awareness, leads, pipeline, etc.)
#   risks: Key risks or failure modes for this channel
# ---------------------------------------------------------------------------

CHANNELS = {
    "content_marketing": {
        "name": "Content Marketing & SEO",
        "category": "Organic",
        "description": "Blog posts, whitepapers, case studies, and SEO-optimized content that attracts inbound leads through organic search. Long-term compounding returns.",
        "effectiveness": {
            "Media/Entertainment": 6,
            "Sports": 5,
            "FinTech": 8,
            "Healthcare": 7,
            "Retail/CPG": 7,
            "Education": 7,
            "SaaS/Tech": 9,
        },
        "budget_tier_fit": ["Startup", "Growth", "Enterprise"],
        "time_to_impact": "3-6 months for SEO traction, 6-12 months for compounding",
        "min_budget": 3000,
        "scaling_notes": "Logarithmic — early content has highest marginal value. Compounds over time as domain authority grows.",
        "best_for": "Thought leadership, inbound lead generation, SEO authority, long-term pipeline",
        "risks": "Slow to produce results. Requires consistency. Content quality directly impacts outcomes.",
    },

    "paid_search": {
        "name": "Paid Search (Google/Bing)",
        "category": "Paid",
        "description": "Search engine advertising targeting high-intent keywords. Captures demand at the moment of search. Pay-per-click model.",
        "effectiveness": {
            "Media/Entertainment": 5,
            "Sports": 4,
            "FinTech": 8,
            "Healthcare": 6,
            "Retail/CPG": 8,
            "Education": 7,
            "SaaS/Tech": 8,
        },
        "budget_tier_fit": ["Startup", "Growth", "Enterprise"],
        "time_to_impact": "1-2 weeks for initial data, 30-60 days for optimization",
        "min_budget": 5000,
        "scaling_notes": "Linear to a point, then CPCs rise as you exhaust high-intent inventory. Best as part of a multi-channel mix.",
        "best_for": "Capturing existing demand, high-intent leads, competitive conquesting",
        "risks": "CPCs increasing 10-15% YoY. Dependent on keyword volume existing. Not effective for category creation.",
    },

    "paid_social": {
        "name": "Paid Social (LinkedIn/Meta)",
        "category": "Paid",
        "description": "Social media advertising for B2B (LinkedIn) and B2C (Meta/Instagram). Powerful targeting by title, company, industry. Drives awareness and leads.",
        "effectiveness": {
            "Media/Entertainment": 7,
            "Sports": 7,
            "FinTech": 7,
            "Healthcare": 5,
            "Retail/CPG": 8,
            "Education": 6,
            "SaaS/Tech": 9,
        },
        "budget_tier_fit": ["Startup", "Growth", "Enterprise"],
        "time_to_impact": "2-4 weeks for initial results, 60-90 days for full optimization",
        "min_budget": 5000,
        "scaling_notes": "Linear with diminishing returns at high spend. LinkedIn is expensive ($8-15 CPC) but high-quality for B2B.",
        "best_for": "Awareness, demand creation, ABM campaigns, retargeting, thought leadership distribution",
        "risks": "LinkedIn CPCs are high. Meta algorithm changes can disrupt performance. Ad fatigue requires constant creative refresh.",
    },

    "events_conferences": {
        "name": "Industry Events & Conferences",
        "category": "Events",
        "description": "Sponsoring, exhibiting, and speaking at industry events. High-touch channel for building relationships and brand credibility.",
        "effectiveness": {
            "Media/Entertainment": 9,
            "Sports": 9,
            "FinTech": 7,
            "Healthcare": 8,
            "Retail/CPG": 7,
            "Education": 8,
            "SaaS/Tech": 7,
        },
        "budget_tier_fit": ["Growth", "Enterprise"],
        "time_to_impact": "1-3 months post-event for pipeline conversion",
        "min_budget": 15000,
        "scaling_notes": "Step function — each event is a fixed cost. ROI depends heavily on event selection and follow-up execution.",
        "best_for": "Relationship building, brand credibility, enterprise pipeline, industry visibility",
        "risks": "Expensive. ROI hard to attribute directly. Requires significant staff time. One bad event selection can waste a quarter's budget.",
    },

    "outbound_sales": {
        "name": "Outbound Sales (SDR/BDR)",
        "category": "Sales",
        "description": "Dedicated sales development reps doing cold outreach via email, phone, and LinkedIn. Proactive pipeline generation.",
        "effectiveness": {
            "Media/Entertainment": 8,
            "Sports": 7,
            "FinTech": 6,
            "Healthcare": 5,
            "Retail/CPG": 6,
            "Education": 5,
            "SaaS/Tech": 8,
        },
        "budget_tier_fit": ["Growth", "Enterprise"],
        "time_to_impact": "30-60 days for first meetings, 90+ days for pipeline",
        "min_budget": 8000,
        "scaling_notes": "Linear — each additional SDR adds roughly proportional pipeline, until market saturation.",
        "best_for": "Enterprise pipeline, ABM, targeted account penetration, market entry",
        "risks": "Requires skilled reps. High burnout rate. Response rates declining industry-wide. Needs strong ICP and messaging.",
    },

    "partnerships": {
        "name": "Strategic Partnerships & Channel",
        "category": "Partner",
        "description": "Co-selling with complementary vendors, technology integrations, reseller agreements. Leverages partner distribution.",
        "effectiveness": {
            "Media/Entertainment": 8,
            "Sports": 8,
            "FinTech": 7,
            "Healthcare": 8,
            "Retail/CPG": 6,
            "Education": 7,
            "SaaS/Tech": 8,
        },
        "budget_tier_fit": ["Growth", "Enterprise"],
        "time_to_impact": "3-6 months to establish, 6-12 months for meaningful revenue",
        "min_budget": 5000,
        "scaling_notes": "Exponential potential but high variance. One great partner can 10x pipeline. Most partnerships underperform expectations.",
        "best_for": "Market expansion, credibility by association, access to established customer bases",
        "risks": "Slow to ramp. Misaligned incentives. Partner sales teams may not prioritize your product. Requires dedicated partner management.",
    },

    "webinars_virtual": {
        "name": "Webinars & Virtual Events",
        "category": "Organic",
        "description": "Educational webinars, virtual workshops, and online events. Cost-effective demand generation and thought leadership.",
        "effectiveness": {
            "Media/Entertainment": 6,
            "Sports": 5,
            "FinTech": 7,
            "Healthcare": 7,
            "Retail/CPG": 6,
            "Education": 8,
            "SaaS/Tech": 8,
        },
        "budget_tier_fit": ["Startup", "Growth", "Enterprise"],
        "time_to_impact": "2-4 weeks per event, ongoing monthly cadence for compounding",
        "min_budget": 2000,
        "scaling_notes": "Low marginal cost per additional attendee. Recordings create evergreen content. Frequency matters more than individual event size.",
        "best_for": "Education, thought leadership, lead nurture, pipeline acceleration",
        "risks": "Webinar fatigue is real — attendance rates have declined 30% since 2021. Quality and topic relevance are critical.",
    },

    "product_led_growth": {
        "name": "Product-Led Growth (PLG)",
        "category": "Product",
        "description": "Free trials, freemium tiers, and self-serve onboarding that lets the product sell itself. Users convert to paid through in-product experience.",
        "effectiveness": {
            "Media/Entertainment": 4,
            "Sports": 3,
            "FinTech": 6,
            "Healthcare": 3,
            "Retail/CPG": 5,
            "Education": 6,
            "SaaS/Tech": 9,
        },
        "budget_tier_fit": ["Startup", "Growth", "Enterprise"],
        "time_to_impact": "30-90 days for initial data, 6-12 months for PLG flywheel",
        "min_budget": 2000,
        "scaling_notes": "Exponential when working — virality and word-of-mouth compound. Requires significant product investment to execute well.",
        "best_for": "SMB acquisition, user-driven expansion, low-touch conversion, viral growth",
        "risks": "Requires product that delivers immediate value. Not suitable for complex enterprise products. Free-to-paid conversion rates are typically 2-5%.",
    },

    "account_based_marketing": {
        "name": "Account-Based Marketing (ABM)",
        "category": "Paid",
        "description": "Targeted campaigns aimed at specific high-value accounts using personalized content, ads, and outreach. Aligns marketing and sales on named accounts.",
        "effectiveness": {
            "Media/Entertainment": 8,
            "Sports": 7,
            "FinTech": 8,
            "Healthcare": 7,
            "Retail/CPG": 6,
            "Education": 5,
            "SaaS/Tech": 9,
        },
        "budget_tier_fit": ["Growth", "Enterprise"],
        "time_to_impact": "60-90 days for engagement signals, 90-180 days for pipeline",
        "min_budget": 10000,
        "scaling_notes": "Scales with the number of target accounts, but quality degrades if you expand the list too broadly. Best for top 50-200 accounts.",
        "best_for": "Enterprise pipeline, high-value accounts, sales-marketing alignment, competitive displacement",
        "risks": "Expensive per account. Requires tight sales-marketing coordination. Data quality is critical — bad account lists waste budget.",
    },

    "community_advocacy": {
        "name": "Community & Customer Advocacy",
        "category": "Organic",
        "description": "Building user communities, customer advisory boards, case study programs, and referral networks. Leverages existing customers as growth engine.",
        "effectiveness": {
            "Media/Entertainment": 6,
            "Sports": 7,
            "FinTech": 6,
            "Healthcare": 6,
            "Retail/CPG": 7,
            "Education": 7,
            "SaaS/Tech": 8,
        },
        "budget_tier_fit": ["Startup", "Growth", "Enterprise"],
        "time_to_impact": "3-6 months to establish, ongoing compounding",
        "min_budget": 2000,
        "scaling_notes": "Slow start but powerful compounding. Customer referrals convert at 3-5x the rate of cold leads and have 16% higher LTV.",
        "best_for": "Referral generation, retention, product feedback, social proof, brand building",
        "risks": "Requires a genuinely good product. Community building is time-intensive. ROI is hard to attribute directly to community efforts.",
    },
}


def get_channel(name: str) -> dict:
    """
    Retrieve a channel definition by its key name.

    Parameters:
        name: Key from the CHANNELS dict (e.g., "content_marketing")

    Returns:
        Full channel definition dict, or empty dict if not found
    """
    return CHANNELS.get(name, {})


def get_channel_names() -> list[str]:
    """Return the list of all channel key names."""
    return list(CHANNELS.keys())


def get_channels_for_vertical(vertical_name: str, min_score: int = 5) -> list[dict]:
    """
    Get all channels with their effectiveness scores for a given vertical,
    filtered to only include channels scoring at or above min_score.

    Parameters:
        vertical_name: Key from the verticals dict (e.g., "SaaS/Tech")
        min_score: Minimum effectiveness score to include (default 5)

    Returns:
        List of channel dicts with 'key', 'name', and 'score', sorted by score desc
    """
    results = []
    for key, channel in CHANNELS.items():
        score = channel["effectiveness"].get(vertical_name, 0)
        if score >= min_score:
            results.append({
                "key": key,
                "name": channel["name"],
                "score": score,
                "category": channel["category"],
                "min_budget": channel["min_budget"],
                "time_to_impact": channel["time_to_impact"],
            })

    # Sort by effectiveness score descending — best channels first
    results.sort(key=lambda x: x["score"], reverse=True)
    return results


def get_channels_for_budget(budget_tier: str) -> list[str]:
    """
    Get channel keys that fit within a given budget tier.

    Parameters:
        budget_tier: "Startup", "Growth", or "Enterprise"

    Returns:
        List of channel key names that work at this budget level
    """
    return [
        key for key, channel in CHANNELS.items()
        if budget_tier in channel["budget_tier_fit"]
    ]
