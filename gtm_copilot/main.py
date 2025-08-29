"""
GTM Copilot CLI

Main entry point for the GTM Copilot system with interactive commands
and RAG-enhanced intelligence for B2B go-to-market operations.
"""

import asyncio
import json
import sys
from datetime import datetime
from typing import Any, Dict, List, Optional

import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.prompt import Prompt, Confirm
from rich.syntax import Syntax

from .agents.orchestrator import Orchestrator
from .utils.config import get_config
from .utils.logging import get_logger


console = Console()
logger = get_logger("gtm_copilot_cli")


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
    console.print(Panel(banner, style="bold blue"))


def print_help():
    """Print help information"""
    help_text = """
    [bold]Available Commands:[/bold]
    
    [green]signals[/green]     - Collect startup/buyer signals from various sources
    [green]leads[/green]       - Generate and score leads from signals
    [green]simulate[/green]    - Run GTM funnel simulations and ROI modeling
    [green]message[/green]     - Generate personalized messaging and positioning
    [green]analyze[/green]     - Analyze performance and provide insights
    [green]pipeline[/green]    - Run full GTM pipeline end-to-end
    [green]optimize[/green]    - Optimize pipeline execution and resource allocation
    [green]status[/green]      - Check system status and agent health
    [green]config[/green]      - View and update configuration
    [green]help[/green]        - Show this help message
    [green]exit[/green]        - Exit GTM Copilot
    
    [bold]Examples:[/bold]
    - signals --keywords "AI, SaaS" --industries "fintech, healthcare"
    - leads --min-score 0.7 --enable-enrichment
    - simulate --scenarios "market,icp,pricing" --budget 50000
    - pipeline --query "Find high-intent SaaS leads" --industries "b2b"
    """
    console.print(Panel(help_text, title="GTM Copilot Help", style="green"))


class GTMCopilotCLI:
    """Main CLI class for GTM Copilot"""
    
    def __init__(self):
        """Initialize CLI"""
        self.orchestrator = Orchestrator()
        self.config = get_config()
        self.session_history = []
    
    async def run_signals(self, **kwargs):
        """Run signal collection"""
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            task = progress.add_task("Collecting signals...", total=None)
            
            try:
                result = await self.orchestrator.run({
                    "query": kwargs.get("query", "Collect startup signals"),
                    "task_type": "signals",
                    "parameters": {
                        "keywords": kwargs.get("keywords", []),
                        "industries": kwargs.get("industries", []),
                        "sources": kwargs.get("sources", ["reddit", "github", "jobs", "news"]),
                        "time_window_hours": kwargs.get("time_window", 24),
                        "min_engagement": kwargs.get("min_engagement", 5)
                    }
                })
                
                progress.update(task, description="✅ Signal collection completed")
                return result
                
            except Exception as e:
                progress.update(task, description=f"❌ Signal collection failed: {str(e)}")
                raise
    
    async def run_leads(self, **kwargs):
        """Run lead generation"""
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            task = progress.add_task("Generating leads...", total=None)
            
            try:
                result = await self.orchestrator.run({
                    "query": kwargs.get("query", "Generate leads from signals"),
                    "task_type": "leads",
                    "parameters": {
                        "signals": kwargs.get("signals", []),
                        "enable_contact_enrichment": kwargs.get("enable_enrichment", True),
                        "enable_intent_analysis": kwargs.get("enable_intent", True),
                        "min_score_threshold": kwargs.get("min_score", 0.6),
                        "max_leads_per_company": kwargs.get("max_leads", 5)
                    }
                })
                
                progress.update(task, description="✅ Lead generation completed")
                return result
                
            except Exception as e:
                progress.update(task, description=f"❌ Lead generation failed: {str(e)}")
                raise
    
    async def run_simulation(self, **kwargs):
        """Run GTM simulation"""
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            task = progress.add_task("Running GTM simulation...", total=None)
            
            try:
                result = await self.orchestrator.run({
                    "query": kwargs.get("query", "Simulate GTM scenarios"),
                    "task_type": "simulation",
                    "parameters": {
                        "leads": kwargs.get("leads", []),
                        "scenarios": kwargs.get("scenarios", ["market", "icp", "messaging", "pricing"]),
                        "budget": kwargs.get("budget", 10000),
                        "timeframe": kwargs.get("timeframe", "6_months"),
                        "assumptions": kwargs.get("assumptions", {})
                    }
                })
                
                progress.update(task, description="✅ GTM simulation completed")
                return result
                
            except Exception as e:
                progress.update(task, description=f"❌ GTM simulation failed: {str(e)}")
                raise
    
    async def run_messaging(self, **kwargs):
        """Run messaging generation"""
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            task = progress.add_task("Generating messaging...", total=None)
            
            try:
                result = await self.orchestrator.run({
                    "query": kwargs.get("query", "Generate personalized messaging"),
                    "task_type": "messaging",
                    "parameters": {
                        "leads": kwargs.get("leads", []),
                        "message_type": kwargs.get("message_type", "outreach"),
                        "tone": kwargs.get("tone", "professional"),
                        "customization_level": kwargs.get("customization", "high"),
                        "include_cta": kwargs.get("include_cta", True)
                    }
                })
                
                progress.update(task, description="✅ Messaging generation completed")
                return result
                
            except Exception as e:
                progress.update(task, description=f"❌ Messaging generation failed: {str(e)}")
                raise
    
    async def run_analytics(self, **kwargs):
        """Run analytics and insights"""
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            task = progress.add_task("Running analytics...", total=None)
            
            try:
                result = await self.orchestrator.run({
                    "query": kwargs.get("query", "Analyze GTM performance"),
                    "task_type": "analytics",
                    "parameters": {
                        "pipeline_results": kwargs.get("pipeline_results", {}),
                        "metrics": kwargs.get("metrics", ["performance", "roi", "optimization"]),
                        "timeframe": kwargs.get("timeframe", "30_days"),
                        "comparison_baseline": kwargs.get("baseline", "previous_period")
                    }
                })
                
                progress.update(task, description="✅ Analytics completed")
                return result
                
            except Exception as e:
                progress.update(task, description=f"❌ Analytics failed: {str(e)}")
                raise
    
    async def run_pipeline(self, **kwargs):
        """Run full GTM pipeline"""
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            task = progress.add_task("Running full GTM pipeline...", total=None)
            
            try:
                result = await self.orchestrator.run({
                    "query": kwargs.get("query", "Execute full GTM pipeline"),
                    "task_type": "full_pipeline",
                    "parameters": {
                        "keywords": kwargs.get("keywords", []),
                        "industries": kwargs.get("industries", []),
                        "sources": kwargs.get("sources", ["reddit", "github", "jobs", "news"]),
                        "time_window_hours": kwargs.get("time_window", 24),
                        "scenarios": kwargs.get("scenarios", ["market", "icp", "messaging", "pricing"]),
                        "budget": kwargs.get("budget", 10000),
                        "message_type": kwargs.get("message_type", "outreach"),
                        "tone": kwargs.get("tone", "professional"),
                        "metrics": kwargs.get("metrics", ["performance", "roi", "optimization"])
                    }
                })
                
                progress.update(task, description="✅ Full pipeline completed")
                return result
                
            except Exception as e:
                progress.update(task, description=f"❌ Full pipeline failed: {str(e)}")
                raise
    
    def display_signals(self, result: Dict[str, Any]):
        """Display signal collection results"""
        signals = result.get("results", {}).get("signals", {}).get("signals", [])
        metadata = result.get("results", {}).get("signals", {}).get("metadata", {})
        
        console.print(f"\n[bold green]📡 Signal Collection Results[/bold green]")
        console.print(f"Total Signals: {metadata.get('total_signals', 0)}")
        console.print(f"Sources Queried: {', '.join(metadata.get('sources_queried', []))}")
        console.print(f"RAG Enhanced: {'✅' if metadata.get('rag_context_used') else '❌'}")
        
        if signals:
            table = Table(title="Collected Signals")
            table.add_column("Company", style="cyan")
            table.add_column("Type", style="magenta")
            table.add_column("Source", style="yellow")
            table.add_column("Confidence", style="green")
            table.add_column("Content", style="white")
            
            for signal in signals[:10]:  # Show top 10
                table.add_row(
                    signal.get("company", "Unknown"),
                    signal.get("signal_type", "unknown"),
                    signal.get("source", "unknown"),
                    f"{signal.get('confidence_score', 0):.2f}",
                    signal.get("content", "")[:50] + "..." if len(signal.get("content", "")) > 50 else signal.get("content", "")
                )
            
            console.print(table)
        else:
            console.print("[yellow]No signals found[/yellow]")
    
    def display_leads(self, result: Dict[str, Any]):
        """Display lead generation results"""
        leads = result.get("results", {}).get("leads", {}).get("leads", [])
        metadata = result.get("results", {}).get("leads", {}).get("metadata", {})
        
        console.print(f"\n[bold green]🚀 Lead Generation Results[/bold green]")
        console.print(f"Total Leads: {metadata.get('total_leads', 0)}")
        console.print(f"High Priority: {metadata.get('high_priority', 0)}")
        console.print(f"Medium Priority: {metadata.get('medium_priority', 0)}")
        console.print(f"Low Priority: {metadata.get('low_priority', 0)}")
        console.print(f"RAG Enhanced: {'✅' if metadata.get('rag_usage') else '❌'}")
        
        if leads:
            table = Table(title="Generated Leads")
            table.add_column("Company", style="cyan")
            table.add_column("Industry", style="magenta")
            table.add_column("Size", style="yellow")
            table.add_column("Score", style="green")
            table.add_column("Contacts", style="blue")
            
            for lead in leads[:10]:  # Show top 10
                table.add_row(
                    lead.get("company_name", "Unknown"),
                    lead.get("industry", "Unknown"),
                    lead.get("company_size", "Unknown"),
                    f"{lead.get('overall_score', 0):.2f}",
                    str(len(lead.get("contacts", [])))
                )
            
            console.print(table)
        else:
            console.print("[yellow]No leads generated[/yellow]")
    
    def display_simulation(self, result: Dict[str, Any]):
        """Display simulation results"""
        simulation = result.get("results", {}).get("simulation", {})
        
        console.print(f"\n[bold green]📊 GTM Simulation Results[/bold green]")
        
        if simulation:
            # Display key metrics
            metrics = simulation.get("metrics", {})
            console.print(f"Projected Revenue: ${metrics.get('projected_revenue', 0):,.0f}")
            console.print(f"ROI: {metrics.get('roi', 0):.1f}%")
            console.print(f"CAC: ${metrics.get('cac', 0):,.0f}")
            console.print(f"LTV: ${metrics.get('ltv', 0):,.0f}")
            
            # Display scenarios
            scenarios = simulation.get("scenarios", {})
            if scenarios:
                table = Table(title="Scenario Analysis")
                table.add_column("Scenario", style="cyan")
                table.add_column("Revenue", style="green")
                table.add_column("ROI", style="yellow")
                table.add_column("Risk", style="red")
                
                for scenario_name, scenario_data in scenarios.items():
                    table.add_row(
                        scenario_name.title(),
                        f"${scenario_data.get('revenue', 0):,.0f}",
                        f"{scenario_data.get('roi', 0):.1f}%",
                        scenario_data.get('risk_level', 'medium')
                    )
                
                console.print(table)
        else:
            console.print("[yellow]No simulation results available[/yellow]")
    
    def display_messaging(self, result: Dict[str, Any]):
        """Display messaging results"""
        messaging = result.get("results", {}).get("messaging", {})
        
        console.print(f"\n[bold green]💬 Messaging Generation Results[/bold green]")
        
        if messaging:
            messages = messaging.get("messages", [])
            console.print(f"Generated Messages: {len(messages)}")
            
            for i, message in enumerate(messages[:5], 1):  # Show first 5
                console.print(f"\n[bold cyan]Message {i}[/bold cyan]")
                console.print(f"Company: {message.get('company', 'Unknown')}")
                console.print(f"Type: {message.get('type', 'unknown')}")
                console.print(f"Tone: {message.get('tone', 'professional')}")
                console.print(f"Content: {message.get('content', '')[:200]}...")
        else:
            console.print("[yellow]No messaging results available[/yellow]")
    
    def display_analytics(self, result: Dict[str, Any]):
        """Display analytics results"""
        analytics = result.get("results", {}).get("analytics", {})
        
        console.print(f"\n[bold green]📈 Analytics Results[/bold green]")
        
        if analytics:
            insights = analytics.get("insights", [])
            metrics = analytics.get("metrics", {})
            
            console.print(f"Key Metrics: {len(metrics)}")
            for metric, value in metrics.items():
                console.print(f"  {metric}: {value}")
            
            if insights:
                console.print(f"\n[bold]Key Insights:[/bold]")
                for insight in insights[:5]:
                    console.print(f"  • {insight}")
        else:
            console.print("[yellow]No analytics results available[/yellow]")
    
    def display_pipeline(self, result: Dict[str, Any]):
        """Display full pipeline results"""
        console.print(f"\n[bold green]🔄 Full Pipeline Results[/bold green]")
        
        results = result.get("results", {})
        metadata = result.get("metadata", {})
        
        console.print(f"Execution Time: {result.get('execution_time', 0):.2f}s")
        console.print(f"RAG Enhanced: {'✅' if metadata.get('rag_enhanced') else '❌'}")
        console.print(f"Agents Used: {', '.join(metadata.get('agents_used', []))}")
        
        # Display results from each step
        if "signals" in results:
            self.display_signals({"results": {"signals": results["signals"]}})
        
        if "leads" in results:
            self.display_leads({"results": {"leads": results["leads"]}})
        
        if "simulation" in results:
            self.display_simulation({"results": {"simulation": results["simulation"]}})
        
        if "messaging" in results:
            self.display_messaging({"results": {"messaging": results["messaging"]}})
        
        if "analytics" in results:
            self.display_analytics({"results": {"analytics": results["analytics"]}})
    
    async def check_status(self):
        """Check system status"""
        try:
            stats = await self.orchestrator.get_pipeline_statistics()
            
            console.print(f"\n[bold green]🔍 System Status[/bold green]")
            
            # Agent health
            agent_health = stats.get("agent_health", {})
            table = Table(title="Agent Health Status")
            table.add_column("Agent", style="cyan")
            table.add_column("Status", style="green")
            table.add_column("RAG Enabled", style="yellow")
            table.add_column("Total Runs", style="blue")
            
            for agent_name, health in agent_health.items():
                status = health.get("status", "unknown")
                rag_enabled = health.get("rag_enabled", False)
                total_runs = health.get("performance_metrics", {}).get("total_runs", 0)
                
                table.add_row(
                    agent_name.title(),
                    "✅ Healthy" if status == "healthy" else "❌ Unhealthy",
                    "✅" if rag_enabled else "❌",
                    str(total_runs)
                )
            
            console.print(table)
            
            # Pipeline metrics
            pipeline_metrics = stats.get("pipeline_metrics", {})
            console.print(f"\n[bold]Pipeline Metrics:[/bold]")
            console.print(f"Total Requests: {pipeline_metrics.get('total_requests', 0)}")
            console.print(f"Successful: {pipeline_metrics.get('successful_requests', 0)}")
            console.print(f"Failed: {pipeline_metrics.get('failed_requests', 0)}")
            console.print(f"Avg Execution Time: {pipeline_metrics.get('avg_execution_time', 0):.2f}s")
            console.print(f"RAG Usage: {pipeline_metrics.get('rag_usage_count', 0)}")
            
        except Exception as e:
            console.print(f"[red]❌ Status check failed: {str(e)}[/red]")
    
    def show_config(self):
        """Show current configuration"""
        console.print(f"\n[bold green]⚙️ Configuration[/bold green]")
        
        config_data = {
            "OpenAI API Key": "✅ Configured" if self.config.openai_api_key else "❌ Not configured",
            "RAG Enabled": "✅" if self.config.enable_rag else "❌",
            "Default Model": self.config.default_model,
            "Log Level": self.config.log_level,
            "Cache TTL": f"{self.config.cache_ttl}s"
        }
        
        for key, value in config_data.items():
            console.print(f"{key}: {value}")


async def main():
    """Main CLI function"""
    print_banner()
    
    cli = GTMCopilotCLI()
    
    console.print("\n[bold]Welcome to GTM Copilot![/bold] Type 'help' for available commands.\n")
    
    while True:
        try:
            # Get user input
            command = Prompt.ask("\n[bold cyan]GTM Copilot[/bold cyan]")
            
            if command.lower() in ['exit', 'quit', 'q']:
                console.print("\n👋 Goodbye! Thanks for using GTM Copilot.")
                break
            
            elif command.lower() == 'help':
                print_help()
            
            elif command.lower() == 'status':
                await cli.check_status()
            
            elif command.lower() == 'config':
                cli.show_config()
            
            elif command.lower().startswith('signals'):
                # Parse signals command
                params = {}
                if '--keywords' in command:
                    keywords = command.split('--keywords')[1].split()[0].split(',')
                    params['keywords'] = [k.strip() for k in keywords]
                if '--industries' in command:
                    industries = command.split('--industries')[1].split()[0].split(',')
                    params['industries'] = [i.strip() for i in industries]
                
                result = await cli.run_signals(**params)
                cli.display_signals(result)
            
            elif command.lower().startswith('leads'):
                # Parse leads command
                params = {}
                if '--min-score' in command:
                    params['min_score'] = float(command.split('--min-score')[1].split()[0])
                if '--enable-enrichment' in command:
                    params['enable_enrichment'] = True
                
                result = await cli.run_leads(**params)
                cli.display_leads(result)
            
            elif command.lower().startswith('simulate'):
                # Parse simulation command
                params = {}
                if '--scenarios' in command:
                    scenarios = command.split('--scenarios')[1].split()[0].split(',')
                    params['scenarios'] = [s.strip() for s in scenarios]
                if '--budget' in command:
                    params['budget'] = int(command.split('--budget')[1].split()[0])
                
                result = await cli.run_simulation(**params)
                cli.display_simulation(result)
            
            elif command.lower().startswith('pipeline'):
                # Parse pipeline command
                params = {}
                if '--query' in command:
                    query = command.split('--query')[1].split('"')[1]
                    params['query'] = query
                if '--industries' in command:
                    industries = command.split('--industries')[1].split()[0].split(',')
                    params['industries'] = [i.strip() for i in industries]
                
                result = await cli.run_pipeline(**params)
                cli.display_pipeline(result)
            
            else:
                console.print(f"[yellow]Unknown command: {command}[/yellow]")
                console.print("Type 'help' for available commands.")
        
        except KeyboardInterrupt:
            console.print("\n\n👋 Goodbye! Thanks for using GTM Copilot.")
            break
        except Exception as e:
            console.print(f"[red]❌ Error: {str(e)}[/red]")
            logger.error(f"CLI error: {str(e)}")


if __name__ == "__main__":
    asyncio.run(main())

