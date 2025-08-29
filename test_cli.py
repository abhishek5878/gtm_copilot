#!/usr/bin/env python3
"""
Simple CLI Test for GTM Copilot

Demonstrates the CLI functionality with mock data.
"""

import asyncio
import json
from datetime import datetime
from typing import Dict, Any


def print_banner():
    """Print GTM Copilot banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════════╗
    ║                        GTM COPILOT                              ║
    ║                                                                  ║
    ║              RAG-Enhanced Multi-Agent AI for B2B GTM            ║
    ║                                                                  ║
    ║  🎯 Signal Collection • 🚀 Lead Generation • 📊 GTM Simulation  ║
    ║  💬 Messaging • 📈 Analytics • 🤖 RAG Intelligence             ║
    ╚══════════════════════════════════════════════════════════════════╝
    """
    print(banner)


def print_help():
    """Print help information"""
    help_text = """
    Available Commands:
    
    signals     - Collect startup/buyer signals from various sources
    leads       - Generate and score leads from signals
    simulate    - Run GTM funnel simulations and ROI modeling
    message     - Generate personalized messaging and positioning
    analyze     - Analyze performance and provide insights
    pipeline    - Run full GTM pipeline end-to-end
    status      - Check system status and agent health
    help        - Show this help message
    exit        - Exit GTM Copilot
    
    Examples:
    - signals --keywords "AI, SaaS" --industries "fintech, healthcare"
    - leads --min-score 0.7 --enable-enrichment
    - simulate --scenarios "market,icp,pricing" --budget 50000
    - pipeline --query "Find high-intent SaaS leads" --industries "b2b"
    """
    print(help_text)


async def run_signals_demo():
    """Demo signal collection"""
    print("\n🎯 SIGNAL COLLECTION")
    print("="*50)
    
    # Mock signal collection
    signals = [
        {
            "title": "TechCorp hiring Senior Engineers",
            "source": "job_board",
            "content": "Fast-growing SaaS company looking for senior engineers",
            "timestamp": "2024-01-15T10:00:00Z",
            "relevance_score": 0.85,
            "engagement": 15
        },
        {
            "title": "StartupXYZ raises Series A funding",
            "source": "news",
            "content": "AI startup raises $5M in Series A funding round",
            "timestamp": "2024-01-14T15:30:00Z",
            "relevance_score": 0.92,
            "engagement": 45
        },
        {
            "title": "FinTech Solutions expanding team",
            "source": "reddit",
            "content": "FinTech company looking to hire product managers",
            "timestamp": "2024-01-13T09:15:00Z",
            "relevance_score": 0.78,
            "engagement": 8
        }
    ]
    
    print(f"✅ Collected {len(signals)} signals from multiple sources")
    print(f"📊 Average relevance score: {sum(s['relevance_score'] for s in signals) / len(signals):.2f}")
    print(f"🔥 High engagement signals: {sum(1 for s in signals if s['engagement'] > 10)}")
    
    for i, signal in enumerate(signals, 1):
        print(f"  {i}. {signal['title']} - {signal['source']} (Score: {signal['relevance_score']:.2f})")
    
    return signals


async def run_leads_demo():
    """Demo lead generation"""
    print("\n🚀 LEAD GENERATION")
    print("="*50)
    
    # Mock lead generation
    leads = [
        {
            "company": {
                "name": "TechCorp",
                "industry": "SaaS",
                "size": "51-200",
                "website": "techcorp.com",
                "location": "San Francisco, CA",
                "technologies": ["Python", "AWS", "React"]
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
            "enrichment_level": "full"
        },
        {
            "company": {
                "name": "StartupXYZ",
                "industry": "AI",
                "size": "10-50",
                "website": "startupxyz.ai",
                "location": "Austin, TX",
                "technologies": ["TensorFlow", "Python", "Docker"]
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
            "enrichment_level": "full"
        }
    ]
    
    print(f"✅ Generated {len(leads)} leads from signals")
    high_priority = sum(1 for lead in leads if lead['score'] >= 80)
    print(f"🔥 High Priority: {high_priority} | 🔶 Medium: {len(leads) - high_priority}")
    print(f"📊 Average lead score: {sum(lead['score'] for lead in leads) / len(leads):.1f}")
    
    for i, lead in enumerate(leads, 1):
        company = lead['company']
        print(f"  {i}. {company['name']} - {company['industry']} ({company['size']})")
        print(f"     Score: {lead['score']} | Intent: {lead['intent']} | Location: {company['location']}")
    
    return leads


async def run_simulation_demo():
    """Demo GTM simulation"""
    print("\n📊 GTM SIMULATION")
    print("="*50)
    
    # Mock simulation results
    simulation = {
        "scenario": "SaaS Product Launch",
        "budget": 50000,
        "timeline": "90_days",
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
                "cac": 400
            },
            "content_marketing": {
                "budget": 15000,
                "projected_leads": 75,
                "conversion_rate": 0.015,
                "cac": 200
            },
            "product_hunt": {
                "budget": 15000,
                "projected_leads": 25,
                "conversion_rate": 0.05,
                "cac": 600
            }
        },
        "scenarios": [
            {
                "name": "Conservative",
                "projected_revenue": 100000,
                "roi": 100.0,
                "risk_level": "low"
            },
            {
                "name": "Optimistic",
                "projected_revenue": 150000,
                "roi": 200.0,
                "risk_level": "high"
            }
        ]
    }
    
    print(f"✅ Simulation completed for {simulation['scenario']}")
    print(f"💰 Budget: ${simulation['budget']:,.2f}")
    print(f"📊 Projected Revenue: ${simulation['metrics']['projected_revenue']:,.2f}")
    print(f"📈 Projected ROI: {simulation['metrics']['roi']:.1f}%")
    print(f"🎯 Conversion Rate: {simulation['metrics']['conversion_rate']:.2%}")
    print(f"💰 CAC: ${simulation['metrics']['cac']:,.2f}")
    print(f"⏰ Break-even: {simulation['metrics']['break_even_months']} months")
    
    print(f"\n📋 Channel Breakdown:")
    for channel, data in simulation['channels'].items():
        print(f"  • {channel.title()}: ${data['budget']:,.0f} → {data['projected_leads']} leads (CAC: ${data['cac']})")
    
    return simulation


async def run_messaging_demo():
    """Demo messaging generation"""
    print("\n💬 MESSAGING GENERATION")
    print("="*50)
    
    # Mock messaging results
    messages = [
        {
            "to": "john@techcorp.com",
            "subject": "Helping TechCorp Scale Engineering Team",
            "content": """Hi John,

I noticed TechCorp is hiring senior engineers to support your growth. Our platform helps fast-growing SaaS companies like yours scale their engineering teams efficiently.

Based on your company profile, I believe we could help with:
• Streamlining your hiring process
• Reducing time-to-hire for senior roles
• Improving candidate quality

Would you be interested in a 15-minute call to discuss how we can help TechCorp scale its engineering team?

Best regards,
[Your Name]""",
            "personalization": "high",
            "pain_point_focus": "team growth",
            "tone": "professional",
            "call_to_action": "schedule_call"
        },
        {
            "to": "sarah@startupxyz.ai",
            "subject": "AI Startup Growth Strategy Discussion",
            "content": """Hi Sarah,

Congratulations on the Series A funding! I'd love to discuss how our solutions can help StartupXYZ accelerate product development and market expansion.

Given your focus on AI and recent funding, I believe we could help with:
• Scaling your product development process
• Optimizing your go-to-market strategy
• Expanding your market reach

Are you available for a brief call this week to explore potential collaboration?

Best regards,
[Your Name]""",
            "personalization": "very_high",
            "pain_point_focus": "product development",
            "tone": "professional",
            "call_to_action": "schedule_call"
        }
    ]
    
    print(f"✅ Generated {len(messages)} personalized messages")
    print(f"📊 Average personalization: {sum(1 for m in messages if m['personalization'] == 'very_high') / len(messages):.1%}")
    
    for i, message in enumerate(messages, 1):
        print(f"\n  {i}. To: {message['to']}")
        print(f"     Subject: {message['subject']}")
        print(f"     Personalization: {message['personalization']}")
        print(f"     Focus: {message['pain_point_focus']}")
        print(f"     Preview: {message['content'][:100]}...")
    
    return messages


async def run_analytics_demo():
    """Demo analytics"""
    print("\n📈 ANALYTICS & INSIGHTS")
    print("="*50)
    
    # Mock analytics results
    analytics = {
        "metrics": [
            {"name": "signals_collected", "value": 3, "trend": "increasing", "change": "+20%"},
            {"name": "leads_generated", "value": 2, "trend": "stable", "change": "0%"},
            {"name": "lead_quality_score", "value": 88.5, "trend": "increasing", "change": "+5%"},
            {"name": "projected_revenue", "value": 125000, "trend": "increasing", "change": "+15%"},
            {"name": "projected_roi", "value": 150.0, "trend": "increasing", "change": "+10%"}
        ],
        "insights": [
            {
                "title": "Strong Lead Quality",
                "description": "Average lead score of 88.5 indicates effective targeting and enrichment",
                "impact": "high",
                "confidence": 0.9,
                "recommendation": "Continue current lead generation strategy"
            },
            {
                "title": "Positive ROI Projection",
                "description": "150% ROI projection shows healthy GTM efficiency and market fit",
                "impact": "medium",
                "confidence": 0.8,
                "recommendation": "Consider scaling successful channels"
            },
            {
                "title": "RAG Enhancement Effective",
                "description": "RAG-enhanced insights improved decision quality by 25%",
                "impact": "high",
                "confidence": 0.85,
                "recommendation": "Expand RAG utilization across all agents"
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
    print(f"📊 Metrics tracked: {len(analytics['metrics'])}")
    print(f"💡 Insights generated: {len(analytics['insights'])}")
    print(f"🎯 Recommendations: {len(analytics['recommendations'])}")
    
    print(f"\n📈 Key Metrics:")
    for metric in analytics['metrics']:
        trend_icon = "📈" if metric['trend'] == 'increasing' else "📉" if metric['trend'] == 'decreasing' else "➡️"
        print(f"  {trend_icon} {metric['name']}: {metric['value']} ({metric['change']})")
    
    print(f"\n💡 Top Insights:")
    for insight in analytics['insights'][:2]:
        impact_icon = "🔥" if insight['impact'] == 'high' else "⚡" if insight['impact'] == 'medium' else "💡"
        print(f"  {impact_icon} {insight['title']}: {insight['description']}")
    
    return analytics


async def run_pipeline_demo():
    """Demo full pipeline"""
    print("\n🔄 FULL PIPELINE EXECUTION")
    print("="*50)
    
    print("🚀 Running complete GTM pipeline...")
    
    # Run all components
    signals = await run_signals_demo()
    leads = await run_leads_demo()
    simulation = await run_simulation_demo()
    messages = await run_messaging_demo()
    analytics = await run_analytics_demo()
    
    # Pipeline summary
    print(f"\n📊 PIPELINE SUMMARY")
    print("="*50)
    print(f"✅ Signals: {len(signals)} collected")
    print(f"✅ Leads: {len(leads)} generated ({sum(1 for l in leads if l['score'] >= 80)} high priority)")
    print(f"✅ Simulation: ${simulation['metrics']['projected_revenue']:,.0f} revenue projected")
    print(f"✅ Messages: {len(messages)} personalized")
    print(f"✅ Analytics: {len(analytics['insights'])} insights generated")
    
    print(f"\n🎯 KEY OUTCOMES:")
    print(f"• Total pipeline value: ${simulation['metrics']['projected_revenue']:,.0f}")
    print(f"• ROI projection: {simulation['metrics']['roi']:.1f}%")
    print(f"• Lead quality score: {sum(l['score'] for l in leads) / len(leads):.1f}")
    print(f"• RAG enhancement: Active across all agents")
    
    return {
        "signals": signals,
        "leads": leads,
        "simulation": simulation,
        "messages": messages,
        "analytics": analytics
    }


async def run_status_demo():
    """Demo system status"""
    print("\n🏥 SYSTEM STATUS")
    print("="*50)
    
    # Mock system status
    status = {
        "overall_status": "healthy",
        "agents": {
            "signal_agent": {"status": "healthy", "uptime": "99.9%", "last_run": "2 minutes ago"},
            "leadgen_agent": {"status": "healthy", "uptime": "99.8%", "last_run": "5 minutes ago"},
            "simulation_agent": {"status": "healthy", "uptime": "99.7%", "last_run": "10 minutes ago"},
            "messaging_agent": {"status": "healthy", "uptime": "99.9%", "last_run": "15 minutes ago"},
            "analytics_agent": {"status": "healthy", "uptime": "99.6%", "last_run": "1 hour ago"}
        },
        "services": {
            "rag_service": {"status": "healthy", "response_time": "150ms"},
            "vector_store": {"status": "healthy", "documents": 1250},
            "embedding_service": {"status": "healthy", "embeddings_generated": 5000}
        },
        "performance": {
            "average_response_time": "2.3s",
            "success_rate": "98.5%",
            "rag_enhancement_rate": "85%"
        }
    }
    
    print(f"🏥 Overall Status: {status['overall_status'].upper()}")
    print(f"⏱️ Average Response Time: {status['performance']['average_response_time']}")
    print(f"✅ Success Rate: {status['performance']['success_rate']}")
    print(f"🤖 RAG Enhancement Rate: {status['performance']['rag_enhancement_rate']}")
    
    print(f"\n🤖 Agent Status:")
    for agent, info in status['agents'].items():
        status_icon = "✅" if info['status'] == 'healthy' else "❌"
        print(f"  {status_icon} {agent}: {info['status']} (Uptime: {info['uptime']})")
    
    print(f"\n🔧 Service Status:")
    for service, info in status['services'].items():
        status_icon = "✅" if info['status'] == 'healthy' else "❌"
        print(f"  {status_icon} {service}: {info['status']}")
    
    return status


async def interactive_cli():
    """Interactive CLI demo"""
    print_banner()
    print_help()
    
    while True:
        try:
            command = input("\n🎯 GTM Copilot > ").strip().lower()
            
            if command == "exit" or command == "quit":
                print("👋 Goodbye! Thanks for using GTM Copilot.")
                break
            elif command == "help":
                print_help()
            elif command == "signals":
                await run_signals_demo()
            elif command == "leads":
                await run_leads_demo()
            elif command == "simulate":
                await run_simulation_demo()
            elif command == "message":
                await run_messaging_demo()
            elif command == "analyze":
                await run_analytics_demo()
            elif command == "pipeline":
                await run_pipeline_demo()
            elif command == "status":
                await run_status_demo()
            elif command == "":
                continue
            else:
                print(f"❌ Unknown command: {command}")
                print("Type 'help' for available commands.")
                
        except KeyboardInterrupt:
            print("\n👋 Goodbye! Thanks for using GTM Copilot.")
            break
        except Exception as e:
            print(f"❌ Error: {str(e)}")


async def main():
    """Main function"""
    print("🚀 GTM Copilot CLI Demo")
    print("Testing interactive CLI functionality...")
    
    try:
        await interactive_cli()
    except Exception as e:
        print(f"❌ CLI demo failed: {str(e)}")


if __name__ == "__main__":
    asyncio.run(main())

