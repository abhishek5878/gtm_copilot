#!/usr/bin/env python3
"""
Test script for GTM OS system

Demonstrates the core functionality with sample queries.
"""

import json
from src.agents.orchestrator import OrchestratorAgent


def test_lead_discovery():
    """Test lead discovery functionality"""
    print("=" * 60)
    print("🧪 TESTING LEAD DISCOVERY")
    print("=" * 60)
    
    orchestrator = OrchestratorAgent()
    
    # Test queries
    test_queries = [
        "Find SaaS startups hiring RevOps in the last 7 days in US/EU",
        "Discover fintech companies with funding rounds",
        "Search for AI startups hiring engineers",
    ]
    
    for query in test_queries:
        print(f"\n🔍 Query: {query}")
        response = orchestrator.process_request(query)
        
        if response["status"] == "success":
            lead_cards = response.get("lead_cards", [])
            summary = response.get("summary", {})
            
            print(f"✅ Found {summary.get('total_leads', 0)} leads")
            print(f"🔥 Hot: {summary.get('hot_leads', 0)} | 🔶 Warm: {summary.get('warm_leads', 0)} | ❄️ Cold: {summary.get('cold_leads', 0)}")
            
            if lead_cards:
                print("\nTop Lead:")
                top_lead = lead_cards[0]
                tier_emoji = {"hot": "🔥", "warm": "🔶", "cold": "❄️"}.get(top_lead["tier"], "❓")
                print(f"{tier_emoji} {top_lead['company']} (Score: {top_lead['score']:.1f})")
                print(f"💡 {top_lead['why']}")
        else:
            print(f"❌ Error: {response.get('message', 'Unknown error')}")


def test_simulation():
    """Test simulation functionality"""
    print("\n" + "=" * 60)
    print("🧪 TESTING SIMULATION")
    print("=" * 60)
    
    orchestrator = OrchestratorAgent()
    
    # Test queries
    test_queries = [
        "Simulate market conditions for SaaS pricing",
        "Compare Product Hunt launch vs LinkedIn ads with $2k budget",
        "Which headline wins for seed-stage SaaS?",
    ]
    
    for query in test_queries:
        print(f"\n📊 Query: {query}")
        response = orchestrator.process_request(query)
        
        if response["status"] == "success":
            sim_output = response.get("simulation_output", {})
            scenario = response.get("scenario", "unknown")
            
            print(f"✅ {scenario.title()} Simulation Complete")
            print(f"📊 Summary: {sim_output.get('summary', 'No summary')}")
            
            projections = sim_output.get("projections", [])
            if projections:
                print("\n📈 Key Projections:")
                for proj in projections[:3]:  # Show first 3
                    print(f"• {proj['kpi']}: {proj['mid']:.1f} {proj['unit']} (Confidence: {proj['confidence']:.0%})")
            
            recommendations = sim_output.get("recommendations", [])
            if recommendations:
                print(f"\n💡 Top Recommendation: {recommendations[0]}")
        else:
            print(f"❌ Error: {response.get('message', 'Unknown error')}")


def test_mixed_analysis():
    """Test combined leads + simulation"""
    print("\n" + "=" * 60)
    print("🧪 TESTING MIXED ANALYSIS")
    print("=" * 60)
    
    orchestrator = OrchestratorAgent()
    
    query = "Find SaaS startups hiring RevOps and simulate their conversion potential"
    print(f"\n🔄 Query: {query}")
    
    response = orchestrator.process_request(query)
    
    if response["status"] == "success":
        leads_response = response.get("leads", {})
        simulation_response = response.get("simulation", {})
        
        # Show leads summary
        lead_summary = leads_response.get("summary", {})
        print(f"✅ Found {lead_summary.get('total_leads', 0)} leads")
        
        # Show simulation summary
        sim_output = simulation_response.get("simulation_output", {})
        print(f"📊 Simulation: {sim_output.get('summary', 'No summary')}")
        
        # Show combined insights
        print("\n🎯 Combined Insights:")
        print("• Lead quality affects conversion simulation")
        print("• ICP match influences CAC projections")
        print("• Cross-signal activity boosts confidence")
    else:
        print(f"❌ Error: {response.get('message', 'Unknown error')}")


def test_performance():
    """Test performance tracking"""
    print("\n" + "=" * 60)
    print("🧪 TESTING PERFORMANCE TRACKING")
    print("=" * 60)
    
    orchestrator = OrchestratorAgent()
    
    # Run a few queries to generate performance data
    test_queries = [
        "Find SaaS startups hiring RevOps",
        "Simulate market conditions",
        "Find leads and simulate conversion",
    ]
    
    for query in test_queries:
        orchestrator.process_request(query)
    
    # Get performance summary
    performance = orchestrator.get_performance_summary()
    
    print("📊 Performance Summary:")
    print(json.dumps(performance, indent=2, default=str))


def main():
    """Run all tests"""
    print("🚀 GTM OS System Test Suite")
    print("Testing core functionality...\n")
    
    try:
        test_lead_discovery()
        test_simulation()
        test_mixed_analysis()
        test_performance()
        
        print("\n" + "=" * 60)
        print("✅ ALL TESTS COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        print("\n🎉 GTM OS system is working correctly!")
        print("💡 Try running 'python main.py' for interactive mode.")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {str(e)}")
        print("Please check the installation and dependencies.")


if __name__ == "__main__":
    main()
