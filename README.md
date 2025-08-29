# GTM OS - Multi-Agent AI for B2B Go-to-Market

GTM OS is a comprehensive AI system that helps early-stage B2B startups run their entire go-to-market operations through intelligent lead discovery, simulation, and execution.

## 🎯 Core Capabilities

1. **Lead Discovery**: Find high-intent leads from public signals with transparent attribution
2. **GTM Simulation**: Test ICP, messaging, channels, pricing, and budgets before spending
3. **Next Actions**: Execute experiments and product-led growth initiatives
4. **Continuous Learning**: Improve from feedback and real results

## 🏗️ Architecture

The system consists of 7 specialized AI agents:

1. **Intent Parser Agent** - Converts free-text goals into structured intent
2. **Source Mapper Agent** - Maps ICP + task to relevant data sources
3. **Fetcher + Normalizer Agent** - Retrieves and normalizes lead data
4. **Attribution & Scoring Agent** - Computes lead scores with explanations
5. **Simulation Agent** - Forecasts GTM outcomes (6 sub-modules)
6. **Experiment Planner Agent** - Converts simulations into actionable tests
7. **Orchestrator Agent** - Routes requests and merges outputs

## 🚀 Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the system
python main.py
```

## 📊 Data Contracts

The system uses standardized data contracts for seamless integration:

- `LeadEvent`: Raw lead data from sources
- `LeadCard`: Processed lead with score and attribution
- `SimulationRequest`: Input for GTM simulations
- `SimulationOutput`: Forecasted outcomes and recommendations
- `ExperimentSpec`: Actionable experiment plans

## 🎮 Usage Examples

### Find Leads
```
"Find SaaS startups hiring RevOps in the last 7 days in US/EU"
```

### Simulate Messaging
```
"Which headline wins for seed-stage SaaS?"
```

### Compare Channels
```
"Compare PH launch vs LinkedIn ads with $2k budget for 14 days"
```

## 🔧 Configuration

- Adjust scoring weights per workspace
- Configure data sources and filters
- Set up CRM integrations (HubSpot, Salesforce, Apollo)
- Customize ICP definitions and success metrics

## 📈 Success Metrics

- Time to first hot lead (target: <2 hours)
- Lead accept rate (target: >60% for hot leads)
- Meeting booking rate per accepted lead
- Forecast accuracy (target: >70%)
- Trial to paid conversion after first lead

## 🤝 Integrations

- **CRM**: HubSpot, Salesforce, Apollo
- **Communication**: Slack, Email
- **Data Sources**: Reddit, GitHub, Job Boards, News, Product Hunt
- **Analytics**: Custom telemetry and learning loops

## 📝 License

MIT License - See LICENSE file for details
