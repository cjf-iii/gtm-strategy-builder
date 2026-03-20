"""
verticals.py — Vertical Market Definitions for GTM Strategy Builder

Each vertical contains rich context about buyer behavior, budget cycles,
competitive landscape, and market characteristics. This data powers the
GTM plan generator by providing industry-specific intelligence that
shapes ICP definitions, channel strategies, and messaging frameworks.

The 7 verticals represent the most common target markets for B2B SaaS,
ad tech, and media technology companies — the domain where CJ Fleming
has 15+ years of direct selling experience.
"""

# ---------------------------------------------------------------------------
# VERTICALS — each entry is a comprehensive market definition
#
# Structure:
#   name: Display name for the vertical
#   description: One-line summary of the market
#   buyer_personas: Who makes buying decisions in this vertical
#   budget_cycle: When budgets are set and when buying windows open
#   avg_deal_cycle: Typical sales cycle length for this vertical
#   pain_points: Top challenges that create buying urgency
#   competitive_landscape: Who the buyer is likely also evaluating
#   market_size: Rough TAM indicator (S/M/L) for sizing expectations
#   regulatory_notes: Compliance or regulatory factors that affect sales
#   icp_firmographics: Ideal customer profile characteristics
#   key_metrics: What success metrics matter to buyers in this vertical
# ---------------------------------------------------------------------------

VERTICALS = {
    "Media/Entertainment": {
        "name": "Media & Entertainment",
        "description": "Broadcasters, streaming platforms, studios, and digital publishers monetizing content and audiences.",
        "buyer_personas": [
            {
                "title": "VP/SVP of Ad Sales",
                "role": "Revenue owner — controls ad inventory pricing and packaging",
                "pain": "Declining linear ratings, pressure to prove cross-platform reach",
                "influence": "Primary decision-maker for ad tech and sales tools",
            },
            {
                "title": "Head of Digital / CTO",
                "role": "Technology evaluator — owns the ad tech stack",
                "pain": "Fragmented systems, manual workflows, data silos",
                "influence": "Technical veto power, integration requirements",
            },
            {
                "title": "CFO / Head of Finance",
                "role": "Budget gatekeeper — approves large purchases",
                "pain": "Revenue diversification, margin pressure from cord-cutting",
                "influence": "Final sign-off on deals above $100K",
            },
        ],
        "budget_cycle": "Annual upfront cycle (May-June for TV), Q4 planning for digital. Scatter market creates mid-year buying windows.",
        "avg_deal_cycle": "60-120 days for mid-market, 120-180 days for enterprise",
        "pain_points": [
            "Linear TV audience erosion — need to prove total audience across platforms",
            "Manual ad operations processes that don't scale",
            "Inability to offer unified cross-platform measurement to advertisers",
            "Advertiser churn due to poor campaign attribution",
            "Revenue pressure from FAST channels and new streaming entrants",
        ],
        "competitive_landscape": "FreeWheel, Xandr, Google Ad Manager, SpotX, Magnite. Incumbents are entrenched but slow to innovate.",
        "market_size": "Large",
        "regulatory_notes": "COPPA for kids content, GDPR/CCPA for audience data, FCC regulations for broadcast.",
        "icp_firmographics": {
            "company_size": "500-10,000 employees",
            "revenue": "$100M-$5B annual revenue",
            "geography": "US-based with global distribution ambitions",
            "tech_maturity": "Mid — legacy systems with modernization pressure",
            "buying_signals": ["RFP issued for ad tech", "New Head of Digital hired", "Streaming launch announced", "Upfront season approaching"],
        },
        "key_metrics": ["Ad revenue per viewer", "Cross-platform reach", "Sell-through rate", "Campaign ROAS for advertisers", "Yield per impression"],
    },

    "Sports": {
        "name": "Sports & Live Events",
        "description": "Leagues, teams, venues, and sports media companies monetizing live audiences and sponsorships.",
        "buyer_personas": [
            {
                "title": "VP of Partnerships / Sponsorships",
                "role": "Revenue owner — manages brand partnerships and sponsorship inventory",
                "pain": "Proving sponsorship ROI to brand partners, inventory fragmentation",
                "influence": "Primary decision-maker for sponsorship tech and measurement",
            },
            {
                "title": "Chief Revenue Officer",
                "role": "Overall revenue strategy across tickets, media rights, sponsorships",
                "pain": "Diversifying beyond game-day revenue, digital monetization",
                "influence": "Executive sponsor for large initiatives",
            },
            {
                "title": "Head of Data & Analytics",
                "role": "Fan data owner — manages CRM and audience insights",
                "pain": "Siloed fan data across ticketing, streaming, social, and venue systems",
                "influence": "Technical evaluator and integration owner",
            },
        ],
        "budget_cycle": "Tied to season calendar. NFL: Q1-Q2 planning. NBA/NHL: Q3 planning. Year-round for multi-sport properties.",
        "avg_deal_cycle": "90-150 days — longer due to committee buying and season timing",
        "pain_points": [
            "Sponsorship ROI measurement is manual and inconsistent",
            "Fan data is siloed across 5+ systems (ticketing, CRM, streaming, social)",
            "Digital rights monetization lags behind traditional media rights",
            "Venue technology is outdated — poor in-venue data capture",
            "Pressure to create year-round engagement beyond the season",
        ],
        "competitive_landscape": "Salesforce (CRM), Braze (engagement), SponsorUnited (sponsorship data), Relo Metrics (sponsorship measurement). Market is fragmented.",
        "market_size": "Medium",
        "regulatory_notes": "COPPA for youth sports, gambling regulations vary by state, NIL rules for college athletics.",
        "icp_firmographics": {
            "company_size": "100-5,000 employees",
            "revenue": "$50M-$2B annual revenue",
            "geography": "US and European leagues, expanding to APAC",
            "tech_maturity": "Low-to-Mid — heavy reliance on spreadsheets and legacy systems",
            "buying_signals": ["New CRO hired", "Season ticket renewal cycle", "New broadcast deal signed", "Digital transformation initiative announced"],
        },
        "key_metrics": ["Sponsorship revenue per fan", "Fan lifetime value", "Digital engagement rate", "Venue attendance vs. streaming viewership", "Partner renewal rate"],
    },

    "FinTech": {
        "name": "Financial Technology",
        "description": "Banks, fintechs, insurance companies, and payment processors acquiring and retaining customers at scale.",
        "buyer_personas": [
            {
                "title": "CMO / VP of Growth",
                "role": "Customer acquisition owner — manages paid and organic channels",
                "pain": "Rising CAC, regulatory constraints on marketing claims, attribution complexity",
                "influence": "Primary decision-maker for marketing and growth tools",
            },
            {
                "title": "Head of Product",
                "role": "Product-led growth owner — drives activation and retention",
                "pain": "Onboarding drop-off, feature adoption, competitive feature parity",
                "influence": "Evaluates tools that integrate with the product experience",
            },
            {
                "title": "CISO / Head of Security",
                "role": "Security and compliance gatekeeper",
                "pain": "Vendor risk assessment, data handling, SOC 2 requirements",
                "influence": "Technical veto power — can kill deals on security grounds",
            },
        ],
        "budget_cycle": "Calendar year planning (Q4 for next year). Fintechs may have rolling budgets tied to funding rounds.",
        "avg_deal_cycle": "90-180 days — security reviews add 30-60 days",
        "pain_points": [
            "Customer acquisition cost (CAC) is rising 15-20% YoY",
            "Regulatory compliance constrains marketing language and targeting",
            "Attribution is broken across online/offline conversion paths",
            "Onboarding drop-off rates of 40-60% for new account openings",
            "Competitive pressure from neobanks and embedded finance",
        ],
        "competitive_landscape": "Braze, Iterable (engagement), Segment, mParticle (CDP), AppsFlyer, Branch (attribution). Heavily invested in martech stacks.",
        "market_size": "Large",
        "regulatory_notes": "SOC 2 Type II required, PCI-DSS for payment data, GLBA for financial data, FINRA for investment firms, state-level lending regulations.",
        "icp_firmographics": {
            "company_size": "200-50,000 employees",
            "revenue": "$50M-$10B annual revenue",
            "geography": "US/UK/EU primarily, expanding to LATAM and APAC",
            "tech_maturity": "High — sophisticated martech and data stacks",
            "buying_signals": ["Series C+ funding round", "New CMO hired", "Compliance initiative launched", "IPO preparation"],
        },
        "key_metrics": ["Customer acquisition cost (CAC)", "Lifetime value (LTV)", "LTV:CAC ratio", "Onboarding completion rate", "Net revenue retention"],
    },

    "Healthcare": {
        "name": "Healthcare & Pharma",
        "description": "Hospital systems, health tech, pharmaceutical companies, and payers improving patient outcomes and operational efficiency.",
        "buyer_personas": [
            {
                "title": "Chief Digital Officer / VP of Digital",
                "role": "Digital transformation leader — modernizing patient experience",
                "pain": "Legacy EHR limitations, patient engagement gaps, data interoperability",
                "influence": "Decision-maker for digital health tools and platforms",
            },
            {
                "title": "VP of Marketing (Pharma)",
                "role": "HCP and patient marketing — drives awareness and script volume",
                "pain": "Regulatory constraints on DTC marketing, measuring campaign impact on scripts",
                "influence": "Budget owner for marketing technology investments",
            },
            {
                "title": "Chief Compliance Officer",
                "role": "Regulatory gatekeeper — ensures HIPAA and FDA compliance",
                "pain": "Vendor compliance assessment, data privacy, audit readiness",
                "influence": "Can delay or kill deals on compliance grounds",
            },
        ],
        "budget_cycle": "Fiscal year varies (many are July-June). Pharma aligns to product launch cycles. Long procurement processes (90-180 days).",
        "avg_deal_cycle": "120-240 days — compliance review is the primary bottleneck",
        "pain_points": [
            "HIPAA compliance creates friction in every vendor evaluation",
            "EHR interoperability — data is trapped in Epic, Cerner, etc.",
            "Patient engagement and retention between visits",
            "Pharma: measuring impact of HCP marketing on prescribing behavior",
            "Staffing shortages creating urgency for automation tools",
        ],
        "competitive_landscape": "Epic (EHR), Veeva (pharma CRM), Salesforce Health Cloud, Phreesia (patient intake). Very sticky incumbents.",
        "market_size": "Large",
        "regulatory_notes": "HIPAA mandatory. FDA regulations for pharma marketing. HITECH Act. State-level telehealth regulations. BAA required for any data handling.",
        "icp_firmographics": {
            "company_size": "1,000-100,000 employees",
            "revenue": "$500M-$50B annual revenue",
            "geography": "US-centric (regulatory environment), expanding to UK/EU",
            "tech_maturity": "Low-to-Mid — heavy legacy tech debt, slow to adopt",
            "buying_signals": ["EHR migration announced", "Digital health initiative launched", "New CDO hired", "FDA approval for new product"],
        },
        "key_metrics": ["Patient satisfaction (NPS)", "Patient acquisition cost", "Readmission rate", "HCP engagement rate", "Time to value for new technology"],
    },

    "Retail/CPG": {
        "name": "Retail & CPG",
        "description": "Retailers, consumer brands, and e-commerce companies driving customer acquisition, retention, and basket size.",
        "buyer_personas": [
            {
                "title": "VP of E-Commerce / Digital",
                "role": "Online revenue owner — manages the digital storefront and conversion",
                "pain": "Rising CPAs, declining organic reach, attribution across online/offline",
                "influence": "Primary decision-maker for e-commerce and digital marketing tools",
            },
            {
                "title": "CMO / VP of Brand Marketing",
                "role": "Brand builder — manages awareness, positioning, and media spend",
                "pain": "Proving brand marketing ROI, media mix optimization, retail media complexity",
                "influence": "Budget owner for large media and marketing investments",
            },
            {
                "title": "Head of Retail Media",
                "role": "Manages retail media network or retail media buying",
                "pain": "Measuring incrementality, managing 10+ retail media networks, unified reporting",
                "influence": "Growing influence — retail media budgets are increasing 30%+ YoY",
            },
        ],
        "budget_cycle": "Calendar year with heavy Q3 planning for holiday season. CPG aligns to brand planning cycles (Q2-Q3).",
        "avg_deal_cycle": "45-90 days for mid-market, 90-150 days for enterprise",
        "pain_points": [
            "Retail media fragmentation — managing Amazon, Walmart, Target, Instacart separately",
            "First-party data strategy needed as cookies deprecate",
            "Proving incrementality of marketing spend vs. organic demand",
            "Omnichannel attribution — connecting online ads to in-store purchases",
            "Margin pressure from private label competition and promotional dependency",
        ],
        "competitive_landscape": "Shopify (e-commerce), Criteo (retail media), Pacvue, Skai (retail media management), Bazaarvoice (UGC/reviews).",
        "market_size": "Large",
        "regulatory_notes": "CCPA/GDPR for consumer data, FTC for advertising claims, FDA for food/supplement claims.",
        "icp_firmographics": {
            "company_size": "500-50,000 employees",
            "revenue": "$100M-$50B annual revenue",
            "geography": "US, UK, EU, expanding to APAC",
            "tech_maturity": "Mid-to-High — sophisticated e-commerce stacks, growing data capabilities",
            "buying_signals": ["DTC launch", "Retail media budget increase", "New CMO hired", "Holiday planning season (Q3)"],
        },
        "key_metrics": ["ROAS", "Customer acquisition cost", "Customer lifetime value", "Basket size", "Repeat purchase rate", "Retail media ROAS"],
    },

    "Education": {
        "name": "Education & EdTech",
        "description": "Universities, K-12 districts, and edtech companies improving student outcomes and institutional efficiency.",
        "buyer_personas": [
            {
                "title": "CIO / VP of Technology",
                "role": "Technology strategy owner — manages the institutional tech stack",
                "pain": "Legacy system integration, cybersecurity, student data privacy",
                "influence": "Primary decision-maker for technology purchases",
            },
            {
                "title": "VP of Enrollment / CMO",
                "role": "Student acquisition — drives applications, enrollment, and yield",
                "pain": "Declining enrollment (demographic cliff), rising CPA for student leads",
                "influence": "Budget owner for enrollment marketing and CRM tools",
            },
            {
                "title": "Provost / Academic Leadership",
                "role": "Academic program owner — evaluates tools that impact learning outcomes",
                "pain": "Student retention, outcome measurement, accreditation requirements",
                "influence": "Senior-level sponsor required for institution-wide purchases",
            },
        ],
        "budget_cycle": "Fiscal year varies (July-June common). State funding cycles affect public institutions. Purchasing peaks in Q1-Q2 for fall implementation.",
        "avg_deal_cycle": "120-180 days — committee-based buying with multiple stakeholders",
        "pain_points": [
            "Enrollment cliff — demographic decline creating existential pressure",
            "Student retention and completion rates under accreditation scrutiny",
            "Legacy SIS and LMS systems that don't integrate",
            "Cybersecurity threats increasing 50%+ YoY",
            "EdTech fatigue — too many tools, not enough adoption",
        ],
        "competitive_landscape": "Salesforce Education Cloud, Ellucian (SIS), Blackboard/Anthology (LMS), Slate (admissions CRM). Long procurement cycles.",
        "market_size": "Medium",
        "regulatory_notes": "FERPA for student data, ADA accessibility requirements, state procurement regulations for public institutions.",
        "icp_firmographics": {
            "company_size": "500-20,000 employees",
            "revenue": "$50M-$5B annual budget",
            "geography": "US-centric, UK/Australia secondary markets",
            "tech_maturity": "Low-to-Mid — budget constraints slow adoption",
            "buying_signals": ["RFP posted on state procurement portal", "New CIO hired", "Accreditation review upcoming", "Strategic plan published"],
        },
        "key_metrics": ["Enrollment yield", "Student retention rate", "Cost per enrolled student", "Net tuition revenue", "Student satisfaction"],
    },

    "SaaS/Tech": {
        "name": "SaaS & Technology",
        "description": "Software companies, cloud platforms, and tech firms scaling revenue through product-led and sales-led motions.",
        "buyer_personas": [
            {
                "title": "VP of Marketing / CMO",
                "role": "Demand generation and brand — owns the pipeline creation target",
                "pain": "Pipeline coverage ratios declining, CAC payback lengthening, PLG vs. sales-led tension",
                "influence": "Primary decision-maker for marketing stack and growth tools",
            },
            {
                "title": "VP of Sales / CRO",
                "role": "Revenue closer — owns quota attainment and sales methodology",
                "pain": "Rep productivity, forecast accuracy, deal velocity",
                "influence": "Decision-maker for sales tech stack and enablement tools",
            },
            {
                "title": "VP of Product",
                "role": "Product strategy — drives PLG motion and product-market fit",
                "pain": "Activation rates, feature adoption, competitive differentiation",
                "influence": "Evaluates tools that integrate with the product experience",
            },
        ],
        "budget_cycle": "Calendar year typical. Startups may have rolling budgets tied to board cycles. Q4 is 'use it or lose it' budget flush.",
        "avg_deal_cycle": "30-60 days for SMB, 60-120 days for mid-market, 120-180 days for enterprise",
        "pain_points": [
            "Pipeline generation is the #1 concern for B2B SaaS in 2024-2025",
            "CAC payback period lengthening as channels get more expensive",
            "PLG vs. sales-led motion tension — how to balance both",
            "Net revenue retention under pressure from churn and downsell",
            "AI is disrupting every category — build vs. buy vs. partner decisions",
        ],
        "competitive_landscape": "Depends on sub-vertical. Martech: HubSpot, Marketo, 6sense. Sales: Salesforce, Gong, Outreach, Clari. Data: Snowflake, Databricks.",
        "market_size": "Large",
        "regulatory_notes": "SOC 2 Type II expected, GDPR for EU customers, emerging AI regulations.",
        "icp_firmographics": {
            "company_size": "50-10,000 employees",
            "revenue": "$10M-$2B ARR",
            "geography": "Global — US, UK, EU, APAC",
            "tech_maturity": "High — sophisticated buyers who evaluate tooling critically",
            "buying_signals": ["Series B+ funding", "New CRO/CMO hired", "IPO preparation", "Category creation initiative", "AI strategy announced"],
        },
        "key_metrics": ["ARR growth rate", "Net revenue retention", "CAC payback period", "Pipeline coverage ratio", "Win rate"],
    },
}


def get_vertical(name: str) -> dict:
    """
    Retrieve a vertical definition by its key name.

    Parameters:
        name: Key from the VERTICALS dict (e.g., "Media/Entertainment")

    Returns:
        Full vertical definition dict, or empty dict if not found
    """
    return VERTICALS.get(name, {})


def get_vertical_names() -> list[str]:
    """Return the list of all vertical key names for dropdown population."""
    return list(VERTICALS.keys())


def get_buyer_personas(vertical_name: str) -> list[dict]:
    """
    Extract buyer personas for a given vertical.

    Parameters:
        vertical_name: Key from the VERTICALS dict

    Returns:
        List of persona dicts with title, role, pain, influence
    """
    vertical = VERTICALS.get(vertical_name, {})
    return vertical.get("buyer_personas", [])
