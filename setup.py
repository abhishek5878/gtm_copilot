#!/usr/bin/env python3
"""
Setup script for GTM OS

Installs dependencies and configures the system for first use.
"""

import os
import sys
import subprocess
import json
from pathlib import Path


def print_banner():
    """Print setup banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                    GTM OS Setup                              ║
    ║              Multi-Agent AI for B2B GTM                      ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)


def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True


def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False


def create_env_file():
    """Create .env file with configuration template"""
    env_template = """# GTM OS Configuration
# Copy this file to .env and fill in your API keys

# OpenAI API (for advanced NLP features)
OPENAI_API_KEY=your_openai_api_key_here

# Reddit API (for Reddit data fetching)
REDDIT_CLIENT_ID=your_reddit_client_id_here
REDDIT_CLIENT_SECRET=your_reddit_client_secret_here

# GitHub API (for GitHub data fetching)
GITHUB_TOKEN=your_github_token_here

# Database settings (optional)
DATABASE_URL=sqlite:///gtm_os.db
REDIS_URL=redis://localhost:6379

# Debug mode
GTM_OS_DEBUG=false
"""
    
    env_file = Path(".env")
    if not env_file.exists():
        with open(env_file, "w") as f:
            f.write(env_template)
        print("✅ Created .env template file")
        print("📝 Please edit .env file with your API keys")
    else:
        print("ℹ️ .env file already exists")


def validate_installation():
    """Validate the installation"""
    print("\n🔍 Validating installation...")
    
    try:
        # Test imports
        from src.agents.orchestrator import OrchestratorAgent
        from src.scoring.lead_scoring import LeadScoringEngine
        from src.models.data_contracts import LeadCard, SimulationOutput
        
        print("✅ All modules imported successfully")
        
        # Test basic functionality
        orchestrator = OrchestratorAgent()
        print("✅ Orchestrator initialized successfully")
        
        # Test a simple query
        response = orchestrator.process_request("Find SaaS startups hiring RevOps")
        if response["status"] == "success":
            print("✅ Basic functionality test passed")
        else:
            print(f"⚠️ Basic functionality test failed: {response.get('message', 'Unknown error')}")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Validation error: {e}")
        return False


def run_test_suite():
    """Run the test suite"""
    print("\n🧪 Running test suite...")
    
    try:
        subprocess.check_call([sys.executable, "test_gtm_os.py"])
        print("✅ All tests passed")
        return True
    except subprocess.CalledProcessError:
        print("❌ Some tests failed")
        return False


def create_sample_config():
    """Create sample configuration files"""
    print("\n📝 Creating sample configuration...")
    
    # Create sample workspace config
    workspace_config = {
        "workspace_id": "demo_workspace",
        "name": "Demo Workspace",
        "scoring_weights": {
            "recency": 0.25,
            "source_trust": 0.20,
            "engagement_quality": 0.20,
            "icp_fit": 0.20,
            "cross_signal_boost": 0.15
        },
        "icp": {
            "industry": "saas",
            "size": "10-50",
            "geo": "us",
            "role": "revops",
            "tech": ["python", "sql", "salesforce"],
            "price_band": "mid-market"
        },
        "sources": ["reddit", "jobs", "news"],
        "success_metrics": ["meetings", "signups", "cac"]
    }
    
    config_dir = Path("configs")
    config_dir.mkdir(exist_ok=True)
    
    with open(config_dir / "demo_workspace.json", "w") as f:
        json.dump(workspace_config, f, indent=2)
    
    print("✅ Created sample workspace configuration")


def print_next_steps():
    """Print next steps for the user"""
    next_steps = """
    🎉 GTM OS Setup Complete!
    
    Next Steps:
    
    1. 🔑 Configure API Keys (optional):
       - Edit .env file with your API keys
       - Set GTM_OS_DEBUG=true for development
    
    2. 🚀 Start Using GTM OS:
       python main.py
    
    3. 🧪 Run Tests:
       python test_gtm_os.py
    
    4. 📚 Examples:
       - leads "Find SaaS startups hiring RevOps"
       - simulate "Compare PH launch vs LinkedIn ads with $2k budget"
       - mixed "Find leads and simulate conversion potential"
    
    5. ⚙️ Customize Configuration:
       - Edit config.py for system-wide settings
       - Create workspace-specific configs in configs/
    
    6. 📖 Documentation:
       - README.md for detailed usage
       - Check inline code comments for API details
    
    Happy GTM-ing! 🚀
    """
    print(next_steps)


def main():
    """Main setup function"""
    print_banner()
    
    print("🚀 Setting up GTM OS...\n")
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Create environment file
    create_env_file()
    
    # Validate installation
    if not validate_installation():
        print("❌ Installation validation failed")
        sys.exit(1)
    
    # Run test suite
    if not run_test_suite():
        print("⚠️ Some tests failed, but installation may still work")
    
    # Create sample configuration
    create_sample_config()
    
    # Print next steps
    print_next_steps()


if __name__ == "__main__":
    main()
