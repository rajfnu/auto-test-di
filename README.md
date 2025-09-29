# Stagehand Evaluation for DataInsight AI

Simple evaluation of Stagehand AI-powered test automation for DataInsight login functionality.

## What This Is

A minimal test to evaluate if **Stagehand** (AI-powered browser automation) can successfully:
1. Login to DataInsight using AI natural language instructions
2. Verify navigation to dashboard with "Starter Project" menu item

## Files

- `stagehand_login_test.py` - Main Stagehand evaluation test
- `.env.example` - Environment variable template
- `requirements.txt` - Python dependencies

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   playwright install
   ```

2. **Configure environment:**
   ```bash
   cp .env.example .env
   # Edit .env with your credentials:
   # MODEL_API_KEY=your_openai_api_key
   # TEST_USERNAME=your_username
   # TEST_PASSWORD=your_password
   ```

3. **Run evaluation:**
   ```bash
   python stagehand_login_test.py
   ```

## Evaluation Results

❌ **STAGEHAND FAILED**

**Issues Found:**
- OpenAI API compatibility errors (`response_format` parameter not supported)
- No form interactions performed due to API failures
- Unable to complete login flow
- Not production-ready

**Recommendation:** Use traditional Playwright automation instead of Stagehand for reliable production use.

## Dependencies

- Python 3.9+
- stagehand
- playwright
- python-dotenv

## Target Application

- **URL:** https://datainsight-v2.ai.ittenv.in/login
- **Success Criteria:** Login and find "Starter Project" in left navigation
- **Result:** Failed due to Stagehand API compatibility issues