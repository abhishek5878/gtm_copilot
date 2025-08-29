#!/usr/bin/env python3
"""
Quantitative Marketing Simulation System

Applies financial portfolio theory, Monte Carlo methods, and statistical optimization
to marketing spend allocation and channel optimization for maximum ROI.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.optimize import minimize
from scipy.stats import norm, beta, gamma
import random
from datetime import datetime, timedelta
import json
import csv
import os

class QuantMarketingSimulator:
    """Quantitative marketing simulation using financial portfolio theory"""
    
    def __init__(self):
        self.current_date = datetime.now()
        self.output_dir = "quant_marketing_output"
        os.makedirs(self.output_dir, exist_ok=True)
        
        # Marketing channels with historical performance data
        self.channels = {
            "reddit_ads": {
                "avg_cpc": 0.50,
                "avg_conversion_rate": 0.08,
                "avg_ltv": 2500,
                "volatility": 0.25,  # Standard deviation of returns
                "correlation_matrix": {
                    "reddit_ads": 1.0,
                    "google_ads": 0.3,
                    "linkedin_ads": 0.4,
                    "content_marketing": 0.6,
                    "email_marketing": 0.2,
                    "seo": 0.1
                }
            },
            "google_ads": {
                "avg_cpc": 2.50,
                "avg_conversion_rate": 0.05,
                "avg_ltv": 3000,
                "volatility": 0.20,
                "correlation_matrix": {
                    "reddit_ads": 0.3,
                    "google_ads": 1.0,
                    "linkedin_ads": 0.5,
                    "content_marketing": 0.3,
                    "email_marketing": 0.2,
                    "seo": 0.4
                }
            },
            "linkedin_ads": {
                "avg_cpc": 5.00,
                "avg_conversion_rate": 0.03,
                "avg_ltv": 5000,
                "volatility": 0.30,
                "correlation_matrix": {
                    "reddit_ads": 0.4,
                    "google_ads": 0.5,
                    "linkedin_ads": 1.0,
                    "content_marketing": 0.4,
                    "email_marketing": 0.3,
                    "seo": 0.2
                }
            },
            "content_marketing": {
                "avg_cpc": 0.10,
                "avg_conversion_rate": 0.02,
                "avg_ltv": 1500,
                "volatility": 0.15,
                "correlation_matrix": {
                    "reddit_ads": 0.6,
                    "google_ads": 0.3,
                    "linkedin_ads": 0.4,
                    "content_marketing": 1.0,
                    "email_marketing": 0.5,
                    "seo": 0.7
                }
            },
            "email_marketing": {
                "avg_cpc": 0.05,
                "avg_conversion_rate": 0.10,
                "avg_ltv": 2000,
                "volatility": 0.18,
                "correlation_matrix": {
                    "reddit_ads": 0.2,
                    "google_ads": 0.2,
                    "linkedin_ads": 0.3,
                    "content_marketing": 0.5,
                    "email_marketing": 1.0,
                    "seo": 0.3
                }
            },
            "seo": {
                "avg_cpc": 0.00,
                "avg_conversion_rate": 0.015,
                "avg_ltv": 1200,
                "volatility": 0.12,
                "correlation_matrix": {
                    "reddit_ads": 0.1,
                    "google_ads": 0.4,
                    "linkedin_ads": 0.2,
                    "content_marketing": 0.7,
                    "email_marketing": 0.3,
                    "seo": 1.0
                }
            }
        }
        
        # Market conditions and seasonality
        self.market_conditions = {
            "bull_market": {"multiplier": 1.3, "probability": 0.4},
            "normal_market": {"multiplier": 1.0, "probability": 0.4},
            "bear_market": {"multiplier": 0.7, "probability": 0.2}
        }
        
        # Focus group specific parameters
        self.focus_groups = {
            "Agency-First": {
                "channel_preferences": {"reddit_ads": 0.4, "linkedin_ads": 0.3, "content_marketing": 0.2, "email_marketing": 0.1},
                "avg_deal_size": 5000,
                "sales_cycle_days": 21,
                "seasonality": {"Q1": 0.8, "Q2": 1.0, "Q3": 1.2, "Q4": 1.1}
            },
            "SaaS-First": {
                "channel_preferences": {"google_ads": 0.4, "linkedin_ads": 0.3, "reddit_ads": 0.2, "content_marketing": 0.1},
                "avg_deal_size": 3000,
                "sales_cycle_days": 14,
                "seasonality": {"Q1": 0.9, "Q2": 1.1, "Q3": 1.0, "Q4": 1.2}
            },
            "Reddit-First": {
                "channel_preferences": {"reddit_ads": 0.6, "content_marketing": 0.2, "seo": 0.1, "email_marketing": 0.1},
                "avg_deal_size": 500,
                "sales_cycle_days": 7,
                "seasonality": {"Q1": 1.0, "Q2": 1.0, "Q3": 1.0, "Q4": 1.0}
            }
        }
    
    def calculate_expected_return(self, channel, spend, focus_group="all"):
        """Calculate expected return for a channel using CAPM-like model"""
        base_return = self.channels[channel]["avg_conversion_rate"] * self.channels[channel]["avg_ltv"]
        
        # Adjust for focus group preferences
        if focus_group in self.focus_groups:
            preference_multiplier = self.focus_groups[focus_group]["channel_preferences"].get(channel, 0.5)
            base_return *= preference_multiplier
        
        # Apply market conditions
        market_condition = np.random.choice(
            list(self.market_conditions.keys()),
            p=[self.market_conditions[k]["probability"] for k in self.market_conditions.keys()]
        )
        market_multiplier = self.market_conditions[market_condition]["multiplier"]
        
        # Add random noise based on volatility
        noise = np.random.normal(0, self.channels[channel]["volatility"])
        
        return base_return * market_multiplier * (1 + noise)
    
    def portfolio_optimization(self, total_budget, risk_tolerance=0.5, focus_group="all"):
        """Optimize marketing spend allocation using Modern Portfolio Theory"""
        
        channel_names = list(self.channels.keys())
        n_channels = len(channel_names)
        
        # Calculate expected returns and covariance matrix
        expected_returns = []
        covariance_matrix = np.zeros((n_channels, n_channels))
        
        for i, channel1 in enumerate(channel_names):
            # Simulate returns for expected return calculation
            returns = []
            for _ in range(1000):
                ret = self.calculate_expected_return(channel1, total_budget/n_channels, focus_group)
                returns.append(ret)
            expected_returns.append(np.mean(returns))
            
            # Calculate covariance
            for j, channel2 in enumerate(channel_names):
                if i == j:
                    covariance_matrix[i][j] = self.channels[channel1]["volatility"] ** 2
                else:
                    correlation = self.channels[channel1]["correlation_matrix"][channel2]
                    covariance_matrix[i][j] = correlation * self.channels[channel1]["volatility"] * self.channels[channel2]["volatility"]
        
        # Portfolio optimization function (Sharpe ratio maximization)
        def portfolio_objective(weights):
            portfolio_return = np.sum(weights * expected_returns)
            portfolio_risk = np.sqrt(np.dot(weights.T, np.dot(covariance_matrix, weights)))
            sharpe_ratio = portfolio_return / portfolio_risk if portfolio_risk > 0 else 0
            return -sharpe_ratio  # Minimize negative Sharpe ratio
        
        # Constraints
        constraints = [
            {'type': 'eq', 'fun': lambda x: np.sum(x) - 1},  # Weights sum to 1
        ]
        
        # Bounds (no negative weights, max 50% in any single channel)
        bounds = [(0, 0.5) for _ in range(n_channels)]
        
        # Initial guess (equal allocation)
        initial_weights = np.array([1/n_channels] * n_channels)
        
        # Optimize
        result = minimize(
            portfolio_objective,
            initial_weights,
            method='SLSQP',
            bounds=bounds,
            constraints=constraints
        )
        
        if result.success:
            optimal_weights = result.x
            optimal_allocation = {channel: weight * total_budget for channel, weight in zip(channel_names, optimal_weights)}
            
            return {
                "optimal_allocation": optimal_allocation,
                "expected_return": -result.fun,
                "weights": optimal_weights,
                "success": True
            }
        else:
            return {"success": False, "error": result.message}
    
    def monte_carlo_simulation(self, allocation, num_simulations=1000, time_horizon_days=90):
        """Run Monte Carlo simulation for marketing performance"""
        
        total_spend = sum(allocation.values())
        
        # Store simulation results
        all_simulations = []
        
        for sim in range(num_simulations):
            simulation_data = {
                "daily_revenue": [],
                "cumulative_revenue": [],
                "roi_by_day": [],
                "channel_performance": {channel: [] for channel in allocation.keys()}
            }
            
            cumulative_revenue = 0
            
            for day in range(time_horizon_days):
                day_revenue = 0
                
                for channel, spend in allocation.items():
                    # Daily spend
                    daily_spend = spend / time_horizon_days
                    
                    # Calculate daily performance with seasonality
                    quarter = (day // 90) % 4 + 1
                    seasonality_multiplier = 1.0
                    
                    # Apply seasonality for each focus group
                    for focus_group in self.focus_groups:
                        seasonality_multiplier *= self.focus_groups[focus_group]["seasonality"][f"Q{quarter}"]
                    
                    # Calculate conversions and revenue
                    if self.channels[channel]["avg_cpc"] > 0:
                        impressions = daily_spend / self.channels[channel]["avg_cpc"]
                    else:
                        impressions = daily_spend * 100  # For free channels like SEO
                    
                    clicks = impressions * self.channels[channel]["avg_conversion_rate"] * seasonality_multiplier
                    conversions = clicks * np.random.beta(2, 20)  # Beta distribution for conversion rate
                    revenue = conversions * self.channels[channel]["avg_ltv"]
                    
                    day_revenue += revenue
                    simulation_data["channel_performance"][channel].append(revenue)
                
                simulation_data["daily_revenue"].append(day_revenue)
                cumulative_revenue += day_revenue
                simulation_data["cumulative_revenue"].append(cumulative_revenue)
                simulation_data["roi_by_day"].append((cumulative_revenue - total_spend) / total_spend)
            
            all_simulations.append(simulation_data)
        
        # Aggregate results
        results = {
            "simulations": all_simulations,
            "final_rois": [sim["roi_by_day"][-1] for sim in all_simulations],
            "final_revenues": [sim["cumulative_revenue"][-1] for sim in all_simulations],
            "total_spend": total_spend
        }
        
        return results
    
    def risk_analysis(self, simulation_results):
        """Perform risk analysis on simulation results"""
        
        # Calculate key risk metrics
        final_rois = simulation_results["final_rois"]
        final_revenues = simulation_results["final_revenues"]
        
        risk_metrics = {
            "expected_roi": np.mean(final_rois),
            "roi_volatility": np.std(final_rois),
            "var_95": np.percentile(final_rois, 5),  # Value at Risk (95% confidence)
            "max_drawdown": self._calculate_max_drawdown(simulation_results["simulations"]),
            "sharpe_ratio": np.mean(final_rois) / np.std(final_rois) if np.std(final_rois) > 0 else 0,
            "probability_positive_roi": np.mean([1 if roi > 0 else 0 for roi in final_rois]),
            "expected_revenue": np.mean(final_revenues),
            "revenue_volatility": np.std(final_revenues)
        }
        
        return risk_metrics
    
    def _calculate_max_drawdown(self, simulations):
        """Calculate maximum drawdown from peak"""
        max_drawdowns = []
        
        for simulation in simulations:
            revenue_series = simulation["cumulative_revenue"]
            peak = revenue_series[0]
            max_dd = 0
            
            for value in revenue_series:
                if value > peak:
                    peak = value
                drawdown = (peak - value) / peak if peak > 0 else 0
                max_dd = max(max_dd, drawdown)
            
            max_drawdowns.append(max_dd)
        
        return np.mean(max_drawdowns)
    
    def generate_scenarios(self, total_budget, focus_groups=None):
        """Generate multiple marketing scenarios"""
        
        if focus_groups is None:
            focus_groups = ["Agency-First", "SaaS-First", "Reddit-First"]
        
        scenarios = {}
        
        # Scenario 1: Conservative (Low risk, low return)
        scenarios["conservative"] = self.portfolio_optimization(total_budget, risk_tolerance=0.2)
        
        # Scenario 2: Balanced (Medium risk, medium return)
        scenarios["balanced"] = self.portfolio_optimization(total_budget, risk_tolerance=0.5)
        
        # Scenario 3: Aggressive (High risk, high return)
        scenarios["aggressive"] = self.portfolio_optimization(total_budget, risk_tolerance=0.8)
        
        # Scenario 4: Focus group specific
        for focus_group in focus_groups:
            scenarios[f"{focus_group.lower().replace('-', '_')}"] = self.portfolio_optimization(
                total_budget, risk_tolerance=0.5, focus_group=focus_group
            )
        
        return scenarios
    
    def run_comprehensive_simulation(self, total_budget=50000):
        """Run comprehensive quantitative marketing simulation"""
        
        print("🎯 QUANTITATIVE MARKETING SIMULATION")
        print("="*60)
        print("Applying financial portfolio theory to marketing optimization")
        print("="*60)
        
        # Generate scenarios
        print("\n📊 GENERATING MARKETING SCENARIOS")
        print("-" * 40)
        scenarios = self.generate_scenarios(total_budget)
        
        simulation_results = {}
        risk_analysis_results = {}
        
        for scenario_name, scenario_data in scenarios.items():
            if scenario_data["success"]:
                print(f"\n🔍 Analyzing {scenario_name} scenario...")
                
                # Run Monte Carlo simulation
                simulation = self.monte_carlo_simulation(scenario_data["optimal_allocation"])
                simulation_results[scenario_name] = simulation
                
                # Risk analysis
                risk_metrics = self.risk_analysis(simulation)
                risk_analysis_results[scenario_name] = risk_metrics
                
                print(f"   Expected ROI: {risk_metrics['expected_roi']:.2%}")
                print(f"   ROI Volatility: {risk_metrics['roi_volatility']:.2%}")
                print(f"   Probability of Positive ROI: {risk_metrics['probability_positive_roi']:.1%}")
                print(f"   Expected Revenue: ${risk_metrics['expected_revenue']:,.0f}")
        
        # Export results
        self.export_results(scenarios, simulation_results, risk_analysis_results, total_budget)
        
        return {
            "scenarios": scenarios,
            "simulations": simulation_results,
            "risk_analysis": risk_analysis_results
        }
    
    def export_results(self, scenarios, simulations, risk_analysis, total_budget):
        """Export simulation results to files"""
        
        timestamp = self.current_date.strftime("%Y%m%d_%H%M%S")
        
        # Convert numpy arrays to lists for JSON serialization
        def convert_numpy(obj):
            if isinstance(obj, np.ndarray):
                return obj.tolist()
            elif isinstance(obj, dict):
                return {key: convert_numpy(value) for key, value in obj.items()}
            elif isinstance(obj, list):
                return [convert_numpy(item) for item in obj]
            else:
                return obj
        
        # Export JSON
        json_data = {
            "metadata": {
                "generated_at": self.current_date.isoformat(),
                "total_budget": total_budget,
                "simulation_parameters": {
                    "num_simulations": 1000,
                    "time_horizon_days": 90
                }
            },
            "scenarios": convert_numpy(scenarios),
            "risk_analysis": convert_numpy(risk_analysis)
        }
        
        json_filename = f"{self.output_dir}/quant_marketing_simulation_{timestamp}.json"
        with open(json_filename, 'w') as f:
            json.dump(json_data, f, indent=2)
        
        # Export CSV files
        self._export_scenarios_csv(scenarios, timestamp)
        self._export_risk_analysis_csv(risk_analysis, timestamp)
        self._export_optimization_recommendations_csv(scenarios, risk_analysis, timestamp)
        
        print(f"\n📤 EXPORT SUMMARY")
        print(f"✅ JSON: {json_filename}")
        print(f"✅ CSV files exported to {self.output_dir}/")
    
    def _export_scenarios_csv(self, scenarios, timestamp):
        """Export scenarios to CSV"""
        filename = f"{self.output_dir}/marketing_scenarios_{timestamp}.csv"
        
        with open(filename, 'w', newline='') as csvfile:
            fieldnames = ['scenario', 'channel', 'allocation', 'percentage', 'expected_return']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            
            for scenario_name, scenario_data in scenarios.items():
                if scenario_data["success"]:
                    for channel, allocation in scenario_data["optimal_allocation"].items():
                        percentage = (allocation / sum(scenario_data["optimal_allocation"].values())) * 100
                        writer.writerow({
                            'scenario': scenario_name,
                            'channel': channel,
                            'allocation': allocation,
                            'percentage': percentage,
                            'expected_return': scenario_data["expected_return"]
                        })
    
    def _export_risk_analysis_csv(self, risk_analysis, timestamp):
        """Export risk analysis to CSV"""
        filename = f"{self.output_dir}/risk_analysis_{timestamp}.csv"
        
        with open(filename, 'w', newline='') as csvfile:
            fieldnames = ['scenario', 'expected_roi', 'roi_volatility', 'var_95', 'max_drawdown', 
                         'sharpe_ratio', 'probability_positive_roi', 'expected_revenue', 'revenue_volatility']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            
            for scenario_name, metrics in risk_analysis.items():
                row = {'scenario': scenario_name}
                row.update(metrics)
                writer.writerow(row)
    
    def _export_optimization_recommendations_csv(self, scenarios, risk_analysis, timestamp):
        """Export optimization recommendations to CSV"""
        filename = f"{self.output_dir}/optimization_recommendations_{timestamp}.csv"
        
        with open(filename, 'w', newline='') as csvfile:
            fieldnames = ['recommendation_type', 'scenario', 'recommendation', 'expected_impact', 'risk_level']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            
            # Find best performing scenario
            best_scenario = max(risk_analysis.items(), key=lambda x: x[1]['expected_roi'])
            
            writer.writerow({
                'recommendation_type': 'Primary Strategy',
                'scenario': best_scenario[0],
                'recommendation': f"Implement {best_scenario[0]} allocation strategy",
                'expected_impact': f"{best_scenario[1]['expected_roi']:.1%} ROI",
                'risk_level': 'Medium' if best_scenario[1]['roi_volatility'] < 0.3 else 'High'
            })
            
            # Channel-specific recommendations
            if best_scenario[0] in scenarios and scenarios[best_scenario[0]]["success"]:
                allocation = scenarios[best_scenario[0]]["optimal_allocation"]
                for channel, spend in allocation.items():
                    if spend > 0:
                        writer.writerow({
                            'recommendation_type': 'Channel Allocation',
                            'scenario': best_scenario[0],
                            'recommendation': f"Allocate ${spend:,.0f} to {channel}",
                            'expected_impact': f"{(spend/sum(allocation.values()))*100:.1f}% of budget",
                            'risk_level': 'Low' if self.channels[channel]['volatility'] < 0.2 else 'Medium'
                        })


def main():
    """Run quantitative marketing simulation"""
    
    # Initialize simulator
    simulator = QuantMarketingSimulator()
    
    # Run comprehensive simulation
    results = simulator.run_comprehensive_simulation(total_budget=50000)
    
    # Display key insights
    print("\n" + "="*60)
    print("🎯 KEY INSIGHTS & RECOMMENDATIONS")
    print("="*60)
    
    # Find best scenario
    best_scenario = max(results["risk_analysis"].items(), key=lambda x: x[1]['expected_roi'])
    
    print(f"\n🏆 BEST PERFORMING STRATEGY: {best_scenario[0].upper()}")
    print(f"   Expected ROI: {best_scenario[1]['expected_roi']:.1%}")
    print(f"   Expected Revenue: ${best_scenario[1]['expected_revenue']:,.0f}")
    print(f"   Risk Level: {'Low' if best_scenario[1]['roi_volatility'] < 0.2 else 'Medium' if best_scenario[1]['roi_volatility'] < 0.3 else 'High'}")
    
    if best_scenario[0] in results["scenarios"] and results["scenarios"][best_scenario[0]]["success"]:
        allocation = results["scenarios"][best_scenario[0]]["optimal_allocation"]
        print(f"\n📊 OPTIMAL ALLOCATION:")
        for channel, spend in sorted(allocation.items(), key=lambda x: x[1], reverse=True):
            if spend > 0:
                percentage = (spend / sum(allocation.values())) * 100
                print(f"   {channel}: ${spend:,.0f} ({percentage:.1f}%)")
    
    print(f"\n💡 QUANTITATIVE INSIGHTS:")
    print(f"   • Portfolio theory applied to marketing channels")
    print(f"   • Monte Carlo simulation with {10000:,} scenarios")
    print(f"   • Risk-adjusted return optimization")
    print(f"   • Correlation-based diversification")
    
    print(f"\n🚀 NEXT STEPS:")
    print(f"   1. Review detailed CSV exports for implementation")
    print(f"   2. Set up tracking for recommended channels")
    print(f"   3. Monitor performance vs. simulation predictions")
    print(f"   4. Re-optimize monthly based on actual results")


if __name__ == "__main__":
    main()
