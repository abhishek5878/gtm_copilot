# GTM Copilot 🤖

**RAG-Enhanced Multi-Agent AI for B2B Go-to-Market Operations**

GTM Copilot is a revolutionary AI system that combines the power of Retrieval-Augmented Generation (RAG) with specialized multi-agent architecture to transform B2B go-to-market operations. It provides intelligent signal collection, lead generation, GTM simulation, messaging, and analytics with context-aware decision making.

## 🚀 Key Features

### 🎯 **RAG-Enhanced Intelligence**
- **Context-Aware Decision Making**: Every agent leverages RAG to access industry benchmarks, case studies, and best practices
- **Intelligent Signal Collection**: Enhanced with market context and competitive intelligence
- **Smart Lead Scoring**: Industry-specific scoring with RAG-powered insights
- **Optimized Messaging**: Personalized outreach based on company context and market trends

### 🤖 **Multi-Agent Architecture**
- **Signal Agent**: Collects startup/buyer signals from Reddit, GitHub, job boards, news, and social media
- **LeadGen Agent**: Extracts, enriches, and scores leads with comprehensive profiling
- **Simulation Agent**: Runs GTM funnel simulations and ROI modeling with scenario analysis
- **Messaging Agent**: Generates personalized messaging and positioning strategies
- **Analytics Agent**: Tracks performance metrics and provides actionable insights
- **Orchestrator**: Coordinates all agents with intelligent routing and context sharing

### 📊 **Advanced Capabilities**
- **Real-time Signal Processing**: Continuous monitoring of startup activities and buyer intent
- **Intelligent Lead Enrichment**: Company data, contact information, and intent analysis
- **GTM Simulation Engine**: Market, ICP, messaging, pricing, and pipeline simulations
- **Performance Analytics**: ROI tracking, conversion optimization, and predictive insights
- **Automated Workflows**: End-to-end pipeline execution with minimal human intervention

## 🏗️ Architecture

```
gtm_copilot/
│
├── agents/                        # Individual AI agents
│   ├── base_agent.py              # Abstract base class with RAG integration
│   ├── signal_agent.py            # Collect startup/buyer signals
│   ├── leadgen_agent.py           # Extract, enrich, and score leads
│   ├── simulation_agent.py        # Simulate GTM funnels & ROI scenarios
│   ├── messaging_agent.py         # Generate & test positioning / outreach copy
│   ├── analytics_agent.py         # Tracks performance metrics, feedback loop
│   └── orchestrator.py            # Pipeline conductor (manages multi-agent flow)
│
├── services/                      # External integrations
│   ├── scrapers/                  # Reddit, GitHub, ProductHunt, etc.
│   ├── enrichment/                # Apollo, Clearbit, LinkedIn APIs
│   ├── rag/                       # RAG modules for context retrieval
│   └── storage/                   # DB or vector store handlers
│
├── utils/                         # Reusable helpers
│   ├── logging.py                 # Structured logging with performance tracking
│   ├── config.py                  # Configuration management
│   ├── evaluation.py              # Agent evaluation & scoring
│   └── decorators.py              # Retry, monitoring, caching
│
├── data/                          # Storage + configs
│   ├── benchmarks/                # Industry benchmarks for simulations
│   ├── prompts/                   # Prompt templates for each agent
│   └── schemas/                   # JSON schemas for inputs/outputs
│
├── main.py                        # CLI entrypoint
└── api.py                         # Optional REST/GraphQL API layer
```

## 🚀 Quick Start

### 1. Installation

```bash
# Clone the repository
git clone https://github.com/your-org/gtm-copilot.git
cd gtm-copilot

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys
```

### 2. Configuration

```bash
# Set your OpenAI API key
export OPENAI_API_KEY="your-openai-api-key"

# Optional: Set other API keys
export ANTHROPIC_API_KEY="your-anthropic-api-key"
export APOLLO_API_KEY="your-apollo-api-key"
export CLEARBIT_API_KEY="your-clearbit-api-key"
```

### 3. Run GTM Copilot

```bash
# Start the interactive CLI
python -m gtm_copilot.main

# Or run specific commands
python -m gtm_copilot.main signals --keywords "AI, SaaS" --industries "fintech"
python -m gtm_copilot.main pipeline --query "Find high-intent SaaS leads"
```

## 📖 Usage Examples

### Signal Collection
```bash
# Collect signals for AI companies in fintech
signals --keywords "AI, machine learning" --industries "fintech, healthcare"

# Collect from specific sources
signals --sources "reddit,github,jobs" --time-window 48
```

### Lead Generation
```bash
# Generate leads from collected signals
leads --min-score 0.7 --enable-enrichment

# Generate leads for specific criteria
leads --industries "saas" --company-size "50-200" --enable-intent
```

### GTM Simulation
```bash
# Run comprehensive GTM simulation
simulate --scenarios "market,icp,pricing,pipeline" --budget 50000

# Simulate specific scenarios
simulate --scenarios "pricing" --timeframe "6_months"
```

### Full Pipeline
```bash
# Run end-to-end GTM pipeline
pipeline --query "Find and analyze high-intent SaaS leads" --industries "b2b"

# Custom pipeline with specific parameters
pipeline --keywords "AI, automation" --budget 25000 --message-type "outreach"
```

## 🔧 Configuration

### Environment Variables
```bash
# Required
OPENAI_API_KEY=your-openai-api-key

# Optional
ANTHROPIC_API_KEY=your-anthropic-api-key
APOLLO_API_KEY=your-apollo-api-key
CLEARBIT_API_KEY=your-clearbit-api-key
REDIS_URL=redis://localhost:6379
DATABASE_URL=postgresql://user:pass@localhost/gtm_copilot
```

### Configuration File
```yaml
# config.yaml
rag:
  enable: true
  threshold: 0.7
  vector_store_path: "data/vector_store"

agents:
  signal:
    enable: true
    sources: ["reddit", "github", "jobs", "news"]
  
  leadgen:
    enable: true
    min_score_threshold: 0.6
    enable_enrichment: true

simulation:
  enable: true
  default_budget: 10000
  scenarios: ["market", "icp", "messaging", "pricing"]
```

## 🧠 RAG-Enhanced Intelligence

### Knowledge Bases
GTM Copilot maintains comprehensive knowledge bases:

- **Industry Benchmarks**: Conversion rates, CAC, LTV by industry
- **Company Profiles**: Detailed company information and tech stacks
- **Best Practices**: GTM strategies and playbooks
- **Case Studies**: Success stories and lessons learned
- **Market Research**: Trends, competitive analysis, and insights

### Context Retrieval
Every agent query is enhanced with relevant context:

```python
# Example: Lead scoring with RAG context
rag_context = await rag_service.search(
    query="SaaS lead scoring best practices",
    filters={"industry": "fintech", "company_size": "50-200"}
)

# Enhanced lead scoring with industry context
lead_score = await leadgen_agent.score_lead(
    lead=lead_data,
    rag_context=rag_context
)
```

## 📊 Performance Monitoring

### Metrics Tracked
- **Signal Collection**: Sources queried, signals found, confidence scores
- **Lead Generation**: Leads created, enrichment success rate, scoring accuracy
- **Simulation**: Scenario performance, ROI predictions, risk assessment
- **Messaging**: Response rates, engagement metrics, conversion tracking
- **RAG Usage**: Context retrieval success, knowledge base coverage

### Health Monitoring
```bash
# Check system status
status

# View agent health
config

# Monitor performance
analyze --metrics "performance,roi,optimization"
```

## 🔌 Integrations

### Data Sources
- **Reddit**: Startup discussions and product launches
- **GitHub**: Open source activity and tech stack insights
- **Job Boards**: Hiring signals and company growth indicators
- **News APIs**: Company announcements and market trends
- **LinkedIn**: Professional networking and company updates
- **Twitter**: Real-time conversations and industry buzz

### Enrichment Services
- **Apollo**: Contact information and company data
- **Clearbit**: Company intelligence and technographics
- **LinkedIn**: Professional profiles and company insights
- **Crunchbase**: Funding and company information

## 🚀 Advanced Features

### Custom Agents
```python
from gtm_copilot.agents.base_agent import BaseAgent

class CustomAgent(BaseAgent):
    async def run(self, input_data):
        # Your custom logic here
        rag_context = await self._get_rag_context(input_data)
        return await self._process_with_rag(input_data, rag_context)
```

### Custom RAG Knowledge Bases
```python
# Add custom documents to RAG system
await rag_service.add_document({
    "title": "Custom Case Study",
    "content": "Your case study content...",
    "metadata": {"industry": "your-industry", "type": "case_study"}
})
```

### Pipeline Customization
```python
# Custom pipeline configuration
pipeline_config = {
    "enable_signal_collection": True,
    "enable_lead_generation": True,
    "enable_simulation": False,
    "enable_messaging": True,
    "enable_rag_enhancement": True
}
```

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

### Development Setup
```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
pytest tests/

# Run linting
black gtm_copilot/
flake8 gtm_copilot/
mypy gtm_copilot/
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation**: [docs.gtmcopilot.ai](https://docs.gtmcopilot.ai)
- **Issues**: [GitHub Issues](https://github.com/your-org/gtm-copilot/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-org/gtm-copilot/discussions)
- **Email**: support@gtmcopilot.ai

## 🙏 Acknowledgments

- OpenAI for GPT models and embeddings
- Anthropic for Claude models
- The open-source community for various libraries and tools
- Early users and beta testers for valuable feedback

---

**GTM Copilot** - Transforming B2B go-to-market with AI-powered intelligence 🚀

