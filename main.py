#!/usr/bin/env python3
"""
GTM OS - Main Application Entry Point

A multi-agent AI system for B2B go-to-market operations.
"""

import json
import sys
from typing import Dict, Any

from src.agents.orchestrator import OrchestratorAgent


def print_banner():
    """Print GTM OS banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                        GTM OS                                ║
    ║              Multi-Agent AI for B2B GTM                      ║
    ║                                                              ║
    ║  🎯 Lead Discovery • 📊 GTM Simulation • 🚀 Next Actions    ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)


def print_help():
    """Print help information"""
    help_text = """
    GTM OS Commands:
    
    help                    - Show this help message
    leads <query>          - Find leads (e.g., "Find SaaS startups hiring RevOps")
    simulate <query>       - Run simulation (e.g., "Simulate PH launch vs LinkedIn ads")
    mixed <query>          - Combined leads + simulation
    performance            - Show system performance metrics
    exit/quit              - Exit the application
    
    Examples:
    - leads "Find SaaS startups hiring RevOps in the last 7 days in US/EU"
    - simulate "Which headline wins for seed-stage SaaS?"
    - simulate "Compare PH launch vs LinkedIn ads with $2k budget for 14 days"
    - mixed "Find leads and simulate their conversion potential"
    """
    print(help_text)


def format_lead_response(response: Dict[str, Any]) -> str:
    """Format lead discovery response for display"""
    if response["status"] != "success":
        return f"❌ Error: {response.get('message', 'Unknown error')}"
    
    lead_cards = response.get("lead_cards", [])
    summary = response.get("summary", {})
    
    output = f"""
    ✅ Found {summary.get('total_leads', 0)} leads
    🔥 Hot: {summary.get('hot_leads', 0)} | 🔶 Warm: {summary.get('warm_leads', 0)} | ❄️ Cold: {summary.get('cold_leads', 0)}
    
    Top Leads:
    """
    
    for i, card in enumerate(lead_cards[:5], 1):  # Show top 5
        tier_emoji = {"hot": "🔥", "warm": "🔶", "cold": "❄️"}.get(card["tier"], "❓")
        output += f"""
    {i}. {tier_emoji} {card['company']} (Score: {card['score']:.1f})
       📍 {card.get('domain', 'N/A')}
       💡 {card['why']}
       🎯 Signals: {', '.join(card['signals'])}
        """
    
    return output


def format_simulation_response(response: Dict[str, Any]) -> str:
    """Format simulation response for display"""
    if response["status"] != "success":
        return f"❌ Error: {response.get('message', 'Unknown error')}"
    
    sim_output = response.get("simulation_output", {})
    scenario = response.get("scenario", "unknown")
    
    output = f"""
    ✅ {scenario.title()} Simulation Complete
    
    📊 Summary:
    {sim_output.get('summary', 'No summary available')}
    
    📈 Projections:
    """
    
    for projection in sim_output.get("projections", []):
        output += f"""
    • {projection['kpi']}: {projection['low']:.1f} - {projection['mid']:.1f} - {projection['high']:.1f} {projection['unit']}
      (Confidence: {projection['confidence']:.0%})
        """
    
    output += "\n💡 Recommendations:\n"
    for rec in sim_output.get("recommendations", []):
        output += f"    • {rec}\n"
    
    output += "\n⚠️ Assumptions:\n"
    for assumption in sim_output.get("assumptions", []):
        output += f"    • {assumption}\n"
    
    return output


def format_mixed_response(response: Dict[str, Any]) -> str:
    """Format mixed response for display"""
    if response["status"] != "success":
        return f"❌ Error: {response.get('message', 'Unknown error')}"
    
    leads_response = response.get("leads", {})
    simulation_response = response.get("simulation", {})
    
    output = "🔄 Combined Analysis Complete\n\n"
    
    # Add leads section
    output += "=" * 50 + "\n"
    output += "LEAD DISCOVERY RESULTS:\n"
    output += format_lead_response(leads_response)
    
    # Add simulation section
    output += "\n" + "=" * 50 + "\n"
    output += "SIMULATION RESULTS:\n"
    output += format_simulation_response(simulation_response)
    
    return output


def main():
    """Main application loop"""
    print_banner()
    print("Welcome to GTM OS! Type 'help' for available commands.\n")
    
    # Initialize the orchestrator
    orchestrator = OrchestratorAgent()
    
    while True:
        try:
            # Get user input
            user_input = input("GTM OS > ").strip()
            
            if not user_input:
                continue
            
            # Parse command
            parts = user_input.split(" ", 1)
            command = parts[0].lower()
            query = parts[1] if len(parts) > 1 else ""
            
            if command in ["exit", "quit"]:
                print("👋 Goodbye! Thanks for using GTM OS.")
                break
            
            elif command == "help":
                print_help()
            
            elif command == "performance":
                performance = orchestrator.get_performance_summary()
                print("\n📊 Performance Summary:")
                print(json.dumps(performance, indent=2, default=str))
            
            elif command == "leads":
                if not query:
                    print("❌ Please provide a query. Example: leads 'Find SaaS startups hiring RevOps'")
                    continue
                
                print(f"\n🔍 Searching for leads: {query}")
                response = orchestrator.process_request(query)
                
                if response["task_type"] == "leads":
                    print(format_lead_response(response))
                else:
                    print(f"⚠️ Query was interpreted as {response['task_type']} instead of leads")
                    print(format_lead_response(response) if response["task_type"] == "leads" else "Unexpected response type")
            
            elif command == "simulate":
                if not query:
                    print("❌ Please provide a query. Example: simulate 'Compare PH launch vs LinkedIn ads'")
                    continue
                
                print(f"\n📊 Running simulation: {query}")
                response = orchestrator.process_request(query)
                
                if response["task_type"] == "simulation":
                    print(format_simulation_response(response))
                else:
                    print(f"⚠️ Query was interpreted as {response['task_type']} instead of simulation")
                    print(format_simulation_response(response) if response["task_type"] == "simulation" else "Unexpected response type")
            
            elif command == "mixed":
                if not query:
                    print("❌ Please provide a query. Example: mixed 'Find leads and simulate conversion'")
                    continue
                
                print(f"\n🔄 Running combined analysis: {query}")
                response = orchestrator.process_request(query)
                
                if response["task_type"] == "mixed":
                    print(format_mixed_response(response))
                else:
                    print(f"⚠️ Query was interpreted as {response['task_type']} instead of mixed")
                    print(format_mixed_response(response) if response["task_type"] == "mixed" else "Unexpected response type")
            
            else:
                # Try to process as a general query
                print(f"\n🤖 Processing query: {user_input}")
                response = orchestrator.process_request(user_input)
                
                if response["status"] == "success":
                    if response["task_type"] == "leads":
                        print(format_lead_response(response))
                    elif response["task_type"] == "simulation":
                        print(format_simulation_response(response))
                    elif response["task_type"] == "mixed":
                        print(format_mixed_response(response))
                    else:
                        print(f"✅ Query processed successfully ({response['task_type']})")
                        print(json.dumps(response, indent=2, default=str))
                else:
                    print(f"❌ Error: {response.get('message', 'Unknown error')}")
                    if "issues" in response:
                        print("Validation issues:")
                        for issue, description in response["issues"].items():
                            print(f"  • {issue}: {description}")
        
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! Thanks for using GTM OS.")
            break
        
        except Exception as e:
            print(f"❌ Unexpected error: {str(e)}")
            print("Type 'help' for available commands or try again.")


if __name__ == "__main__":
    main()
