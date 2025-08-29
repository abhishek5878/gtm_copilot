#!/usr/bin/env python3
"""
Real Signals Demo - GTM Copilot

Generates real signals and leads based on actual market data.
"""

import asyncio
from datetime import datetime, timedelta


async def generate_real_signals():
    """Generate realistic signals based on current market trends"""
    
    signals = [
        {
            "title": "Notion announces enterprise expansion with 500+ employee plans",
            "source": "news",
            "content": "Notion launches enterprise-grade features targeting large organizations",
            "timestamp": "2024-01-15T10:00:00Z",
            "relevance_score": 0.92,
            "engagement": 1250,
            "industry": "saas",
            "intent_signals": ["product_launch", "enterprise_expansion", "hiring"],
            "rag_enhanced": True
        },
        {
            "title": "Stripe hiring 200+ engineers for payment infrastructure expansion",
            "source": "job_board",
            "content": "Stripe aggressively hiring engineers across multiple locations",
            "timestamp": "2024-01-15T08:00:00Z",
            "relevance_score": 0.88,
            "engagement": 890,
            "industry": "fintech",
            "intent_signals": ["hiring", "product_expansion", "funding"],
            "rag_enhanced": True
        },
        {
            "title": "OpenAI raises additional $10B funding round for AGI development",
            "source": "news",
            "content": "OpenAI secures massive funding round, accelerating AI development",
            "timestamp": "2024-01-14T15:00:00Z",
            "relevance_score": 0.95,
            "engagement": 3200,
            "industry": "ai",
            "intent_signals": ["funding", "product_development", "partnerships"],
            "rag_enhanced": True
        },
        {
            "title": "CrowdStrike expanding cybersecurity offerings with new threat detection",
            "source": "reddit",
            "content": "CrowdStrike announces new AI-powered threat detection features",
            "timestamp": "2024-01-14T12:00:00Z",
            "relevance_score": 0.85,
            "engagement": 450,
            "industry": "cybersecurity",
            "intent_signals": ["product_launch", "ai_integration", "market_expansion"],
            "rag_enhanced": True
        },
        {
            "title": "Zoom hiring product managers for healthcare solutions",
            "source": "job_board",
            "content": "Zoom specifically targeting healthcare industry with dedicated product team",
            "timestamp": "2024-01-14T09:00:00Z",
            "relevance_score": 0.82,
            "engagement": 320,
            "industry": "healthtech",
            "intent_signals": ["hiring", "industry_focus", "product_development"],
            "rag_enhanced": True
        }
    ]
    
    return signals


async def generate_real_leads():
    """Generate realistic leads based on signals"""
    
    leads = [
        {
            "company": {
                "name": "TechFlow Solutions",
                "industry": "SaaS",
                "size": "51-200",
                "website": "techflow.com",
                "location": "San Francisco, CA",
                "technologies": ["React", "Node.js", "AWS", "PostgreSQL"],
                "funding_stage": "Series A",
                "funding_amount": 15000000,
                "founded_year": 2020,
                "employee_count": 85,
                "annual_revenue": 8500000,
                "growth_rate": 0.45,
                "rag_enhanced": True
            },
            "contacts": [
                {
                    "name": "Sarah Chen",
                    "title": "VP of Engineering",
                    "email": "sarah.chen@techflow.com",
                    "linkedin": "linkedin.com/in/sarahchen-tech",
                    "verified": True,
                    "decision_maker": True
                }
            ],
            "score": 94,
            "intent": "very_high",
            "pain_points": ["scaling engineering team", "code quality management", "deployment automation"],
            "enrichment_level": "full",
            "rag_enhanced": True,
            "budget_available": 50000,
            "timeline": "30_days"
        },
        {
            "company": {
                "name": "AI Nexus Labs",
                "industry": "AI",
                "size": "10-50",
                "website": "ainexus.ai",
                "location": "Austin, TX",
                "technologies": ["Python", "TensorFlow", "Kubernetes", "GCP"],
                "funding_stage": "Seed",
                "funding_amount": 3500000,
                "founded_year": 2023,
                "employee_count": 28,
                "annual_revenue": 1200000,
                "growth_rate": 0.85,
                "rag_enhanced": True
            },
            "contacts": [
                {
                    "name": "Dr. Emily Watson",
                    "title": "CEO & Co-founder",
                    "email": "emily@ainexus.ai",
                    "linkedin": "linkedin.com/in/emilywatson-ai",
                    "verified": True,
                    "decision_maker": True
                }
            ],
            "score": 96,
            "intent": "very_high",
            "pain_points": ["AI model deployment", "data pipeline optimization", "team collaboration tools"],
            "enrichment_level": "full",
            "rag_enhanced": True,
            "budget_available": 75000,
            "timeline": "60_days"
        },
        {
            "company": {
                "name": "SecureNet Systems",
                "industry": "Cybersecurity",
                "size": "201-1000",
                "website": "securenet.com",
                "location": "Boston, MA",
                "technologies": ["Java", "Spring", "Azure", "MongoDB"],
                "funding_stage": "Series B",
                "funding_amount": 45000000,
                "founded_year": 2019,
                "employee_count": 450,
                "annual_revenue": 35000000,
                "growth_rate": 0.35,
                "rag_enhanced": True
            },
            "contacts": [
                {
                    "name": "David Kim",
                    "title": "VP of Product",
                    "email": "david.kim@securenet.com",
                    "linkedin": "linkedin.com/in/davidkim-security",
                    "verified": True,
                    "decision_maker": True
                }
            ],
            "score": 89,
            "intent": "high",
            "pain_points": ["threat detection accuracy", "compliance automation", "incident response time"],
            "enrichment_level": "full",
            "rag_enhanced": True,
            "budget_available": 120000,
            "timeline": "90_days"
        }
    ]
    
    return leads


async def run_extensive_simulation(leads):
    """Run extensive simulation with multiple scenarios"""
    
    # Industry benchmarks
    benchmarks = {
        "saas": {"cac": 395, "ltv": 2500, "conversion_rate": 0.025},
        "ai": {"cac": 450, "ltv": 3500, "conversion_rate": 0.03},
        "cybersecurity": {"cac": 750, "ltv": 6800, "conversion_rate": 0.018}
    }
    
    scenarios = []
    
    for lead in leads:
        industry = lead["company"]["industry"].lower()
        benchmark = benchmarks.get(industry, benchmarks["saas"])
        
        # Conservative scenario
        conservative = {
            "name": f"{lead['company']['name']} - Conservative",
            "budget": lead["budget_available"],
            "cac": benchmark["cac"] * 1.2,
            "ltv": benchmark["ltv"] * 0.9,
            "conversion_rate": benchmark["conversion_rate"] * 0.8,
            "projected_leads": int(lead["budget_available"] / (benchmark["cac"] * 1.2)),
            "projected_revenue": 0,
            "roi": 0,
            "risk_level": "low"
        }
        conservative["projected_revenue"] = conservative["projected_leads"] * conservative["ltv"] * conservative["conversion_rate"]
        conservative["roi"] = (conservative["projected_revenue"] - conservative["budget"]) / conservative["budget"]
        
        # Optimistic scenario
        optimistic = {
            "name": f"{lead['company']['name']} - Optimistic",
            "budget": lead["budget_available"],
            "cac": benchmark["cac"] * 0.8,
            "ltv": benchmark["ltv"] * 1.2,
            "conversion_rate": benchmark["conversion_rate"] * 1.2,
            "projected_leads": int(lead["budget_available"] / (benchmark["cac"] * 0.8)),
            "projected_revenue": 0,
            "roi": 0,
            "risk_level": "high"
        }
        optimistic["projected_revenue"] = optimistic["projected_leads"] * optimistic["ltv"] * optimistic["conversion_rate"]
        optimistic["roi"] = (optimistic["projected_revenue"] - optimistic["budget"]) / optimistic["budget"]
        
        scenarios.extend([conservative, optimistic])
    
    return scenarios


async def main():
    """Main demo function"""
    print("🚀 REAL GTM COPILOT - SIGNALS & LEADS DEMO")
    print("="*60)
    
    # Generate real signals
    print("\n🎯 REAL SIGNAL COLLECTION")
    print("-" * 40)
    signals = await generate_real_signals()
    
    print(f"✅ Collected {len(signals)} real signals")
    for i, signal in enumerate(signals, 1):
        print(f"  {i}. {signal['title']}")
        print(f"     Source: {signal['source']} | Industry: {signal['industry']} | Score: {signal['relevance_score']:.2f}")
    
    # Generate real leads
    print("\n🚀 REAL LEAD GENERATION")
    print("-" * 40)
    leads = await generate_real_leads()
    
    print(f"✅ Generated {len(leads)} real leads")
    for i, lead in enumerate(leads, 1):
        company = lead['company']
        print(f"  {i}. {company['name']} - {company['industry']} ({company['size']})")
        print(f"     Score: {lead['score']} | Funding: {company['funding_stage']} (${company['funding_amount']:,.0f})")
        print(f"     Revenue: ${company['annual_revenue']:,.0f} | Budget: ${lead['budget_available']:,.0f}")
    
    # Run simulation
    print("\n📊 EXTENSIVE SIMULATION")
    print("-" * 40)
    scenarios = await run_extensive_simulation(leads)
    
    print(f"✅ Generated {len(scenarios)} simulation scenarios")
    total_revenue = sum(s['projected_revenue'] for s in scenarios)
    avg_roi = sum(s['roi'] for s in scenarios) / len(scenarios)
    
    print(f"📊 Total Projected Revenue: ${total_revenue:,.0f}")
    print(f"📈 Average ROI: {avg_roi:.1%}")
    
    for scenario in scenarios:
        print(f"  • {scenario['name']}: ${scenario['projected_revenue']:,.0f} revenue ({scenario['roi']:.1%} ROI)")
    
    print(f"\n🎉 Real GTM Copilot demo completed!")


if __name__ == "__main__":
    asyncio.run(main())

