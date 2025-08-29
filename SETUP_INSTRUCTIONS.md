# GTM Copilot Setup Instructions

## 🔑 API Configuration

To use GTM Copilot with real data, you need to configure your API keys. Create a `.env` file in the root directory with the following variables:

```bash
# Reddit API Configuration
REDDIT_CLIENT_ID=your_reddit_client_id_here
REDDIT_CLIENT_SECRET=your_reddit_client_secret_here
REDDIT_USER_AGENT=python:demoapp:v1.0.0 (by u/your_reddit_username)

# GitHub API Configuration
GITHUB_TOKEN=your_github_token_here

# Apollo API Configuration
APOLLO_API_KEY=your_apollo_api_key_here

# Airtable API Configuration
AIRTABLE_API_KEY=your_airtable_api_key_here
AIRTABLE_BASE_ID=your_airtable_base_id_here

# Firecrawl API Configuration
FIRECRAWL_API_KEY=your_firecrawl_api_key_here

# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Optional: Logging Configuration
LOG_LEVEL=INFO
```

## 🚀 Getting Started

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure your API keys** in the `.env` file (see above)

3. **Run the demo:**
   ```bash
   python real_gtm_demo.py
   ```

## 📊 Available Demos

- `real_gtm_demo.py` - Main GTM Copilot demo with real data
- `real_data_simulation_demo.py` - Extensive simulation with real market data
- `real_usable_leads_demo.py` - Focus on finding usable leads
- `quant_marketing_simulation.py` - Quantitative marketing analysis

## 🔒 Security Note

- Never commit your `.env` file to version control
- The `.gitignore` file is configured to exclude sensitive files
- API keys in the code have been replaced with environment variables

## 📈 Features

- **Real Signal Collection** from Reddit, GitHub, and other sources
- **Lead Generation** with contact enrichment via Apollo
- **AI-Powered Scoring** using OpenAI
- **Data Storage** in Airtable
- **Comprehensive Analytics** and reporting
