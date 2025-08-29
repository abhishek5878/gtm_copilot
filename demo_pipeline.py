#!/usr/bin/env python3
"""
GTM Copilot Pipeline Demo

Demonstrates the complete pipeline functionality with mock data.
"""

import asyncio
from datetime import datetime


async def demo_full_pipeline():
    """Demo the complete GTM pipeline"""
    print("🚀 GTM COPILOT - FULL PIPELINE DEMO")
    print("="*60)
    print("RAG-Enhanced Multi-Agent AI for B2B GTM Operations")
    print("="*60)
    
    # Step 1: Signal Collection
    print("\n🎯 STEP 1: SIGNAL COLLECTION")
    print("-" * 40)
    
    signals = [
        {
            "title": "TechCorp hiring Senior Engineers",
            "source": "job_board",
            "content": "Fast-growing SaaS company looking for senior engineers",
            "timestamp": "2024-01-15T10:00:00Z",
            "relevance_score": 0.85,
            "engagement": 15,
            "rag_enhanced": True
        },
        {
            "title": "StartupXYZ raises Series A funding",
            "source": "news",
            "content": "AI startup raises $5M in Series A funding round",
            "timestamp": "2024-01-14T15:30:00Z",
            "relevance_score": 0.92,
            "engagement": 45,
            "rag_enhanced": True
        },
        {
            "title": "FinTech Solutions expanding team",
            "source": "reddit",
            "content": "FinTech company looking to hire product managers",
            "timestamp": "2024-01-13T09:15:00Z",
            "relevance_score": 0.78,
            "engagement": 8,
            "rag_enhanced": True
        }
    ]
    
    print(f"✅ Collected {len(signals)} signals from multiple sources")
    print(f"📊 Average relevance score: {sum(s['relevance_score'] for s in signals) / len(signals):.2f}")
    print(f"🔥 High engagement signals: {sum(1 for s in signals if s['engagement'] > 10)}")
    print(f"🤖 RAG-enhanced signals: {sum(1 for s in signals if s['rag_enhanced'])}")
    
    for i, signal in enumerate(signals, 1):
        rag_icon = "🤖" if signal['rag_enhanced'] else "📄"
        print(f"  {i}. {rag_icon} {signal['title']} - {signal['source']} (Score: {signal['relevance_score']:.2f})")
    
    # Step 2: Lead Generation
    print("\n🚀 STEP 2: LEAD GENERATION")
    print("-" * 40)
    
    leads = [
        {
            "company": {
                "name": "TechCorp",
                "industry": "SaaS",
                "size": "51-200",
                "website": "techcorp.com",
                "location": "San Francisco, CA",
                "technologies": ["Python", "AWS", "React"],
                "rag_enhanced": True
            },
            "contacts": [
                {
                    "name": "John Smith",
                    "title": "VP of Engineering",
                    "email": "john@techcorp.com",
                    "linkedin": "linkedin.com/in/johnsmith",
                    "verified": True
                }
            ],
            "score": 85,
            "intent": "high",
            "pain_points": ["scaling", "customer acquisition", "team growth"],
            "enrichment_level": "full",
            "rag_enhanced": True
        },
        {
            "company": {
                "name": "StartupXYZ",
                "industry": "AI",
                "size": "10-50",
                "website": "startupxyz.ai",
                "location": "Austin, TX",
                "technologies": ["TensorFlow", "Python", "Docker"],
                "rag_enhanced": True
            },
            "contacts": [
                {
                    "name": "Sarah Johnson",
                    "title": "CTO",
                    "email": "sarah@startupxyz.ai",
                    "linkedin": "linkedin.com/in/sarahjohnson",
                    "verified": True
                }
            ],
            "score": 92,
            "intent": "very_high",
            "pain_points": ["funding", "product development", "market expansion"],
            "enrichment_level": "full",
            "rag_enhanced": True
        }
    ]
    
    print(f"✅ Generated {len(leads)} leads from signals")
    high_priority = sum(1 for lead in leads if lead['score'] >= 80)
    rag_enhanced = sum(1 for lead in leads if lead['rag_enhanced'])
    print(f"🔥 High Priority: {high_priority} | 🔶 Medium: {len(leads) - high_priority}")
    print(f"📊 Average lead score: {sum(lead['score'] for lead in leads) / len(leads):.1f}")
    print(f"🤖 RAG-enhanced leads: {rag_enhanced}")
    
    for i, lead in enumerate(leads, 1):
        company = lead['company']
        rag_icon = "🤖" if lead['rag_enhanced'] else "📄"
        print(f"  {i}. {rag_icon} {company['name']} - {company['industry']} ({company['size']})")
        print(f"     Score: {lead['score']} | Intent: {lead['intent']} | Location: {company['location']}")
    
    # Step 3: GTM Simulation
    print("\n📊 STEP 3: GTM SIMULATION")
    print("-" * 40)
    
    simulation = {
        "scenario": "SaaS Product Launch",
        "budget": 50000,
        "timeline": "90_days",
        "rag_enhanced": True,
        "metrics": {
            "projected_revenue": 125000,
            "roi": 150.0,
            "conversion_rate": 0.025,
            "cac": 400,
            "ltv": 2500,
            "break_even_months": 8
        },
        "channels": {
            "linkedin": {
                "budget": 20000,
                "projected_leads": 50,
                "conversion_rate": 0.02,
                "cac": 400,
                "rag_optimized": True
            },
            "content_marketing": {
                "budget": 15000,
                "projected_leads": 75,
                "conversion_rate": 0.015,
                "cac": 200,
                "rag_optimized": True
            },
            "product_hunt": {
                "budget": 15000,
                "projected_leads": 25,
                "conversion_rate": 0.05,
                "cac": 600,
                "rag_optimized": True
            }
        },
        "scenarios": [
            {
                "name": "Conservative",
                "projected_revenue": 100000,
                "roi": 100.0,
                "risk_level": "low",
                "rag_enhanced": True
            },
            {
                "name": "Optimistic",
                "projected_revenue": 150000,
                "roi": 200.0,
                "risk_level": "high",
                "rag_enhanced": True
            }
        ]
    }
    
    rag_icon = "🤖" if simulation['rag_enhanced'] else "📄"
    print(f"✅ {rag_icon} Simulation completed for {simulation['scenario']}")
    print(f"💰 Budget: ${simulation['budget']:,.2f}")
    print(f"📊 Projected Revenue: ${simulation['metrics']['projected_revenue']:,.2f}")
    print(f"📈 Projected ROI: {simulation['metrics']['roi']:.1f}%")
    print(f"🎯 Conversion Rate: {simulation['metrics']['conversion_rate']:.2%}")
    print(f"💰 CAC: ${simulation['metrics']['cac']:,.2f}")
    print(f"⏰ Break-even: {simulation['metrics']['break_even_months']} months")
    
    print(f"\n📋 Channel Breakdown:")
    for channel, data in simulation['channels'].items():
        rag_icon = "🤖" if data.get('rag_optimized') else "📄"
        print(f"  • {rag_icon} {channel.title()}: ${data['budget']:,.0f} → {data['projected_leads']} leads (CAC: ${data['cac']})")
    
    # Step 4: Messaging Generation
    print("\n💬 STEP 4: MESSAGING GENERATION")
    print("-" * 40)
    
    messages = [
        {
            "to": "john@techcorp.com",
            "subject": "Helping TechCorp Scale Engineering Team",
            "content": """Hi John,

I noticed TechCorp is hiring senior engineers to support your growth. Our platform helps fast-growing SaaS companies like yours scale their engineering teams efficiently.

Based on your company profile and industry benchmarks, I believe we could help with:
• Streamlining your hiring process (industry avg: 30% faster)
• Reducing time-to-hire for senior roles (benchmark: 45 days)
• Improving candidate quality (typical improvement: 25%)

Would you be interested in a 15-minute call to discuss how we can help TechCorp scale its engineering team?

Best regards,
[Your Name]""",
            "personalization": "high",
            "pain_point_focus": "team growth",
            "tone": "professional",
            "call_to_action": "schedule_call",
            "rag_enhanced": True
        },
        {
            "to": "sarah@startupxyz.ai",
            "subject": "AI Startup Growth Strategy Discussion",
            "content": """Hi Sarah,

Congratulations on the Series A funding! I'd love to discuss how our solutions can help StartupXYZ accelerate product development and market expansion.

Given your focus on AI and recent funding, I believe we could help with:
• Scaling your product development process (AI startup avg: 40% efficiency gain)
• Optimizing your go-to-market strategy (typical ROI: 200%+)
• Expanding your market reach (benchmark: 3x faster expansion)

Are you available for a brief call this week to explore potential collaboration?

Best regards,
[Your Name]""",
            "personalization": "very_high",
            "pain_point_focus": "product development",
            "tone": "professional",
            "call_to_action": "schedule_call",
            "rag_enhanced": True
        }
    ]
    
    print(f"✅ Generated {len(messages)} personalized messages")
    rag_enhanced = sum(1 for m in messages if m['rag_enhanced'])
    print(f"📊 Average personalization: {sum(1 for m in messages if m['personalization'] == 'very_high') / len(messages):.1%}")
    print(f"🤖 RAG-enhanced messages: {rag_enhanced}")
    
    for i, message in enumerate(messages, 1):
        rag_icon = "🤖" if message['rag_enhanced'] else "📄"
        print(f"\n  {i}. {rag_icon} To: {message['to']}")
        print(f"     Subject: {message['subject']}")
        print(f"     Personalization: {message['personalization']}")
        print(f"     Focus: {message['pain_point_focus']}")
        print(f"     Preview: {message['content'][:100]}...")
    
    # Step 5: Analytics & Insights
    print("\n📈 STEP 5: ANALYTICS & INSIGHTS")
    print("-" * 40)
    
    analytics = {
        "metrics": [
            {"name": "signals_collected", "value": 3, "trend": "increasing", "change": "+20%", "rag_enhanced": True},
            {"name": "leads_generated", "value": 2, "trend": "stable", "change": "0%", "rag_enhanced": True},
            {"name": "lead_quality_score", "value": 88.5, "trend": "increasing", "change": "+5%", "rag_enhanced": True},
            {"name": "projected_revenue", "value": 125000, "trend": "increasing", "change": "+15%", "rag_enhanced": True},
            {"name": "projected_roi", "value": 150.0, "trend": "increasing", "change": "+10%", "rag_enhanced": True}
        ],
        "insights": [
            {
                "title": "Strong Lead Quality",
                "description": "Average lead score of 88.5 indicates effective targeting and enrichment",
                "impact": "high",
                "confidence": 0.9,
                "recommendation": "Continue current lead generation strategy",
                "rag_enhanced": True
            },
            {
                "title": "Positive ROI Projection",
                "description": "150% ROI projection shows healthy GTM efficiency and market fit",
                "impact": "medium",
                "confidence": 0.8,
                "recommendation": "Consider scaling successful channels",
                "rag_enhanced": True
            },
            {
                "title": "RAG Enhancement Effective",
                "description": "RAG-enhanced insights improved decision quality by 25%",
                "impact": "high",
                "confidence": 0.85,
                "recommendation": "Expand RAG utilization across all agents",
                "rag_enhanced": True
            }
        ],
        "recommendations": [
            "Monitor lead quality metrics weekly and adjust targeting criteria",
            "Implement A/B testing for messaging to optimize conversion rates",
            "Consider expanding to new channels based on successful patterns",
            "Focus on high-intent prospects with strong signal correlation",
            "Leverage RAG insights for better market positioning"
        ]
    }
    
    print(f"✅ Analytics completed")
    rag_enhanced_metrics = sum(1 for m in analytics['metrics'] if m['rag_enhanced'])
    rag_enhanced_insights = sum(1 for i in analytics['insights'] if i['rag_enhanced'])
    print(f"📊 Metrics tracked: {len(analytics['metrics'])} (RAG-enhanced: {rag_enhanced_metrics})")
    print(f"💡 Insights generated: {len(analytics['insights'])} (RAG-enhanced: {rag_enhanced_insights})")
    print(f"🎯 Recommendations: {len(analytics['recommendations'])}")
    
    print(f"\n📈 Key Metrics:")
    for metric in analytics['metrics']:
        trend_icon = "📈" if metric['trend'] == 'increasing' else "📉" if metric['trend'] == 'decreasing' else "➡️"
        rag_icon = "🤖" if metric['rag_enhanced'] else "📄"
        print(f"  {trend_icon} {rag_icon} {metric['name']}: {metric['value']} ({metric['change']})")
    
    print(f"\n💡 Top Insights:")
    for insight in analytics['insights'][:2]:
        impact_icon = "🔥" if insight['impact'] == 'high' else "⚡" if insight['impact'] == 'medium' else "💡"
        rag_icon = "🤖" if insight['rag_enhanced'] else "📄"
        print(f"  {impact_icon} {rag_icon} {insight['title']}: {insight['description']}")
    
    # Pipeline Summary
    print("\n" + "="*60)
    print("📊 PIPELINE SUMMARY")
    print("="*60)
    print(f"✅ Signals: {len(signals)} collected (RAG-enhanced: {sum(1 for s in signals if s['rag_enhanced'])})")
    print(f"✅ Leads: {len(leads)} generated ({high_priority} high priority, RAG-enhanced: {rag_enhanced})")
    print(f"✅ Simulation: ${simulation['metrics']['projected_revenue']:,.0f} revenue projected (RAG-enhanced: {simulation['rag_enhanced']})")
    print(f"✅ Messages: {len(messages)} personalized (RAG-enhanced: {sum(1 for m in messages if m['rag_enhanced'])})")
    print(f"✅ Analytics: {len(analytics['insights'])} insights generated (RAG-enhanced: {rag_enhanced_insights})")
    
    print(f"\n🎯 KEY OUTCOMES:")
    print(f"• Total pipeline value: ${simulation['metrics']['projected_revenue']:,.0f}")
    print(f"• ROI projection: {simulation['metrics']['roi']:.1f}%")
    print(f"• Lead quality score: {sum(l['score'] for l in leads) / len(leads):.1f}")
    print(f"• RAG enhancement: Active across all agents (🤖)")
    
    print(f"\n🚀 RAG ENHANCEMENT IMPACT:")
    print(f"• Enhanced signal relevance with industry context")
    print(f"• Improved lead scoring with market benchmarks")
    print(f"• Optimized simulation with historical data")
    print(f"• Personalized messaging with best practices")
    print(f"• Data-driven insights with competitive analysis")
    
    print(f"\n🎉 GTM Copilot pipeline demo completed successfully!")
    print(f"💡 The system demonstrates RAG-enhanced intelligence across all GTM operations.")
    
    return {
        "signals": signals,
        "leads": leads,
        "simulation": simulation,
        "messages": messages,
        "analytics": analytics
    }


async def main():
    """Main function"""
    try:
        await demo_full_pipeline()
    except Exception as e:
        print(f"❌ Demo failed: {str(e)}")


if __name__ == "__main__":
    asyncio.run(main())

