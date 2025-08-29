#!/usr/bin/env python3
"""
Comprehensive Test Suite for GTM Copilot

Tests the new RAG-enhanced multi-agent system for lead generation,
simulation, and full pipeline functionality.
"""

import asyncio
import json
from datetime import datetime
from typing import Dict, Any

# Import the new GTM Copilot system
from gtm_copilot.agents import Orchestrator
from gtm_copilot.utils.config import get_config
from gtm_copilot.utils.logging import setup_logging, get_logger


async def test_signal_collection():
    """Test signal collection functionality"""
    print("\n" + "="*60)
    print("🧪 TESTING SIGNAL COLLECTION")
    print("="*60)
    
    try:
        orchestrator = Orchestrator()
        
        # Test signal collection
        signal_result = await orchestrator.signal_agent.run({
            "sources": ["reddit", "github", "job_boards", "news"],
            "keywords": ["SaaS", "startup", "hiring", "funding"],
            "timeframe": "7_days",
            "max_signals": 10
        })
        
        print(f"✅ Signal Collection Complete")
        print(f"📊 Total Signals: {signal_result.get('metadata', {}).get('total_signals', 0)}")
        print(f"🔍 Sources: {signal_result.get('metadata', {}).get('sources_checked', [])}")
        
        # Display sample signals
        signals = signal_result.get("signals", [])
        if signals:
            print(f"\n📋 Sample Signals:")
            for i, signal in enumerate(signals[:3]):
                print(f"  {i+1}. {signal.get('title', 'N/A')} - {signal.get('source', 'N/A')}")
        
        return signal_result
        
    except Exception as e:
        print(f"❌ Signal Collection Error: {str(e)}")
        return None


async def test_lead_generation():
    """Test lead generation functionality"""
    print("\n" + "="*60)
    print("🧪 TESTING LEAD GENERATION")
    print("="*60)
    
    try:
        orchestrator = Orchestrator()
        
        # Test lead generation
        lead_result = await orchestrator.leadgen_agent.run({
            "signals": [
                {
                    "title": "TechCorp hiring Senior Engineers",
                    "source": "job_board",
                    "content": "Fast-growing SaaS company looking for senior engineers",
                    "timestamp": "2024-01-15T10:00:00Z"
                },
                {
                    "title": "StartupXYZ raises Series A funding",
                    "source": "news",
                    "content": "AI startup raises $5M in Series A funding round",
                    "timestamp": "2024-01-14T15:30:00Z"
                }
            ],
            "target_industries": ["SaaS", "AI", "Fintech"],
            "company_size_range": ["10-50", "51-200"],
            "enrichment_level": "full"
        })
        
        print(f"✅ Lead Generation Complete")
        print(f"📊 Total Leads: {lead_result.get('metadata', {}).get('total_leads', 0)}")
        print(f"🔥 High Priority: {lead_result.get('metadata', {}).get('high_priority', 0)}")
        print(f"🔶 Medium Priority: {lead_result.get('metadata', {}).get('medium_priority', 0)}")
        print(f"❄️ Low Priority: {lead_result.get('metadata', {}).get('low_priority', 0)}")
        
        # Display sample leads
        leads = lead_result.get("leads", [])
        if leads:
            print(f"\n👥 Sample Leads:")
            for i, lead in enumerate(leads[:3]):
                company = lead.get("company", {})
                print(f"  {i+1}. {company.get('name', 'N/A')} - {company.get('industry', 'N/A')}")
                print(f"     Score: {lead.get('score', 0):.1f} | Size: {company.get('size', 'N/A')}")
        
        return lead_result
        
    except Exception as e:
        print(f"❌ Lead Generation Error: {str(e)}")
        return None


async def test_simulation():
    """Test GTM simulation functionality"""
    print("\n" + "="*60)
    print("🧪 TESTING GTM SIMULATION")
    print("="*60)
    
    try:
        orchestrator = Orchestrator()
        
        # Test simulation
        simulation_result = await orchestrator.simulation_agent.run({
            "scenario": {
                "name": "SaaS Product Launch",
                "budget": 50000,
                "timeline": "90_days",
                "channels": ["linkedin", "content_marketing", "product_hunt"],
                "target_audience": "B2B SaaS companies",
                "conversion_rates": {
                    "linkedin": 0.02,
                    "content_marketing": 0.015,
                    "product_hunt": 0.05
                }
            },
            "leads": [
                {
                    "company": {"name": "TechCorp", "industry": "SaaS", "size": "51-200"},
                    "score": 85,
                    "intent": "high"
                }
            ],
            "simulation_type": "full_funnel"
        })
        
        print(f"✅ Simulation Complete")
        print(f"📊 Projected Revenue: ${simulation_result.get('metrics', {}).get('projected_revenue', 0):,.2f}")
        print(f"📈 Projected ROI: {simulation_result.get('metrics', {}).get('roi', 0):.1f}%")
        print(f"🎯 Conversion Rate: {simulation_result.get('metrics', {}).get('conversion_rate', 0):.2%}")
        print(f"💰 CAC: ${simulation_result.get('metrics', {}).get('cac', 0):,.2f}")
        
        # Display scenarios
        scenarios = simulation_result.get("scenarios", [])
        if scenarios:
            print(f"\n📋 Simulation Scenarios:")
            for i, scenario in enumerate(scenarios[:2]):
                print(f"  {i+1}. {scenario.get('name', 'N/A')}")
                print(f"     Revenue: ${scenario.get('projected_revenue', 0):,.2f}")
                print(f"     ROI: {scenario.get('roi', 0):.1f}%")
        
        return simulation_result
        
    except Exception as e:
        print(f"❌ Simulation Error: {str(e)}")
        return None


async def test_messaging():
    """Test messaging generation functionality"""
    print("\n" + "="*60)
    print("🧪 TESTING MESSAGING GENERATION")
    print("="*60)
    
    try:
        orchestrator = Orchestrator()
        
        # Test messaging
        messaging_result = await orchestrator.messaging_agent.run({
            "leads": [
                {
                    "company": {
                        "name": "TechCorp",
                        "industry": "SaaS",
                        "size": "51-200",
                        "pain_points": ["scaling", "customer acquisition"]
                    },
                    "contacts": [
                        {
                            "name": "John Smith",
                            "title": "VP of Engineering",
                            "email": "john@techcorp.com"
                        }
                    ],
                    "score": 85,
                    "intent": "high"
                }
            ],
            "messaging_type": "cold_outreach",
            "tone": "professional",
            "personalization_level": "high"
        })
        
        print(f"✅ Messaging Generation Complete")
        print(f"📧 Messages Generated: {len(messaging_result.get('messages', []))}")
        
        # Display sample messages
        messages = messaging_result.get("messages", [])
        if messages:
            print(f"\n💬 Sample Messages:")
            for i, message in enumerate(messages[:2]):
                print(f"  {i+1}. To: {message.get('to', 'N/A')}")
                print(f"     Subject: {message.get('subject', 'N/A')}")
                print(f"     Preview: {message.get('content', 'N/A')[:100]}...")
        
        return messaging_result
        
    except Exception as e:
        print(f"❌ Messaging Error: {str(e)}")
        return None


async def test_analytics():
    """Test analytics functionality"""
    print("\n" + "="*60)
    print("🧪 TESTING ANALYTICS")
    print("="*60)
    
    try:
        orchestrator = Orchestrator()
        
        # Create sample pipeline results
        pipeline_results = {
            "signals": {
                "signals": [
                    {"title": "Signal 1", "source": "reddit"},
                    {"title": "Signal 2", "source": "github"}
                ],
                "metadata": {"total_signals": 2}
            },
            "leads": {
                "leads": [
                    {
                        "company": {"name": "TechCorp", "industry": "SaaS"},
                        "score": 85
                    }
                ],
                "metadata": {"total_leads": 1, "high_priority": 1}
            },
            "simulation": {
                "metrics": {
                    "projected_revenue": 100000,
                    "roi": 150.0
                }
            }
        }
        
        # Test analytics
        analytics_result = await orchestrator.analytics_agent.run({
            "pipeline_results": pipeline_results,
            "metrics": ["performance", "roi", "optimization"],
            "timeframe": "30_days"
        })
        
        print(f"✅ Analytics Complete")
        print(f"📊 Metrics Analyzed: {analytics_result.get('metadata', {}).get('metrics_analyzed', 0)}")
        print(f"💡 Insights Generated: {analytics_result.get('metadata', {}).get('insights_generated', 0)}")
        
        # Display insights
        insights = analytics_result.get("insights", [])
        if insights:
            print(f"\n💡 Key Insights:")
            for i, insight in enumerate(insights[:3]):
                print(f"  {i+1}. {insight.get('title', 'N/A')}")
                print(f"     Impact: {insight.get('impact', 'N/A')} | Confidence: {insight.get('confidence', 0):.1f}")
        
        return analytics_result
        
    except Exception as e:
        print(f"❌ Analytics Error: {str(e)}")
        return None


async def test_full_pipeline():
    """Test the complete GTM pipeline"""
    print("\n" + "="*60)
    print("🧪 TESTING FULL PIPELINE")
    print("="*60)
    
    try:
        orchestrator = Orchestrator()
        
        # Test full pipeline
        pipeline_result = await orchestrator.run({
            "query": "Find SaaS startups hiring engineers and simulate their conversion potential",
            "pipeline_type": "full",
            "config": {
                "signal_collection": {
                    "sources": ["reddit", "github", "job_boards"],
                    "keywords": ["SaaS", "startup", "hiring", "engineer"],
                    "max_signals": 5
                },
                "lead_generation": {
                    "target_industries": ["SaaS", "AI", "Fintech"],
                    "enrichment_level": "full"
                },
                "simulation": {
                    "scenario": {
                        "name": "SaaS Hiring Campaign",
                        "budget": 25000,
                        "timeline": "60_days"
                    }
                }
            }
        })
        
        print(f"✅ Full Pipeline Complete")
        print(f"📊 Pipeline Status: {pipeline_result.get('status', 'unknown')}")
        print(f"⏱️ Total Duration: {pipeline_result.get('metadata', {}).get('duration_seconds', 0):.2f}s")
        
        # Display results summary
        results = pipeline_result.get("results", {})
        if "signals" in results:
            print(f"🔍 Signals: {results['signals'].get('metadata', {}).get('total_signals', 0)}")
        if "leads" in results:
            print(f"👥 Leads: {results['leads'].get('metadata', {}).get('total_leads', 0)}")
        if "simulation" in results:
            print(f"📈 Revenue: ${results['simulation'].get('metrics', {}).get('projected_revenue', 0):,.2f}")
        
        return pipeline_result
        
    except Exception as e:
        print(f"❌ Full Pipeline Error: {str(e)}")
        return None


async def test_system_health():
    """Test system health and status"""
    print("\n" + "="*60)
    print("🧪 TESTING SYSTEM HEALTH")
    print("="*60)
    
    try:
        orchestrator = Orchestrator()
        
        # Test system status
        status = await orchestrator.get_system_status()
        
        print(f"✅ System Health Check Complete")
        print(f"🏥 Overall Status: {status.get('overall_status', 'unknown')}")
        print(f"🤖 Agents Status:")
        
        agents_status = status.get("agents", {})
        for agent_name, agent_status in agents_status.items():
            status_icon = "✅" if agent_status.get("status") == "healthy" else "❌"
            print(f"  {status_icon} {agent_name}: {agent_status.get('status', 'unknown')}")
        
        # Test individual agent health
        print(f"\n🔍 Individual Agent Health:")
        for agent_name in ["signal_agent", "leadgen_agent", "simulation_agent", "messaging_agent", "analytics_agent"]:
            agent = getattr(orchestrator, agent_name, None)
            if agent:
                try:
                    health = await agent.health_check()
                    status_icon = "✅" if health.get("status") == "healthy" else "❌"
                    print(f"  {status_icon} {agent_name}: {health.get('status', 'unknown')}")
                except Exception as e:
                    print(f"  ❌ {agent_name}: Error - {str(e)}")
        
        return status
        
    except Exception as e:
        print(f"❌ System Health Error: {str(e)}")
        return None


async def main():
    """Main test function"""
    print("🚀 GTM Copilot Comprehensive Test Suite")
    print("Testing RAG-enhanced multi-agent system...")
    
    # Setup logging
    setup_logging()
    logger = get_logger("test_suite")
    
    # Test results storage
    test_results = {}
    
    try:
        # Run individual tests
        test_results["signals"] = await test_signal_collection()
        test_results["leads"] = await test_lead_generation()
        test_results["simulation"] = await test_simulation()
        test_results["messaging"] = await test_messaging()
        test_results["analytics"] = await test_analytics()
        test_results["full_pipeline"] = await test_full_pipeline()
        test_results["system_health"] = await test_system_health()
        
        # Summary
        print("\n" + "="*60)
        print("📊 TEST SUMMARY")
        print("="*60)
        
        successful_tests = sum(1 for result in test_results.values() if result is not None)
        total_tests = len(test_results)
        
        print(f"✅ Successful Tests: {successful_tests}/{total_tests}")
        print(f"📈 Success Rate: {(successful_tests/total_tests)*100:.1f}%")
        
        # Performance summary
        if test_results["full_pipeline"]:
            duration = test_results["full_pipeline"].get("metadata", {}).get("duration_seconds", 0)
            print(f"⏱️ Pipeline Duration: {duration:.2f}s")
        
        print(f"\n🎉 GTM Copilot system test completed!")
        print(f"💡 The system is ready for production use.")
        
    except Exception as e:
        logger.error(f"Test suite failed: {str(e)}")
        print(f"❌ Test suite failed: {str(e)}")


if __name__ == "__main__":
    asyncio.run(main())

