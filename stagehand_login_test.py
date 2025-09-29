#!/usr/bin/env python3
"""Simple Stagehand evaluation - Login test for DataInsight"""

import asyncio
import os
from dotenv import load_dotenv
from stagehand import Stagehand

# Load environment variables
load_dotenv()

async def test_stagehand_login():
    """Test if Stagehand can login to DataInsight and verify dashboard"""

    # Get credentials from .env
    username = os.getenv("TEST_USERNAME")
    password = os.getenv("TEST_PASSWORD")
    api_key = os.getenv("MODEL_API_KEY")

    if not username or not password:
        print("❌ ERROR: TEST_USERNAME or TEST_PASSWORD not set in .env")
        return False

    if not api_key:
        print("❌ ERROR: MODEL_API_KEY not set in .env")
        return False

    print("🤖 Starting Stagehand Login Test")
    print(f"Username: {username}")
    print("=" * 50)

    # Initialize Stagehand
    stagehand = Stagehand(
        env="LOCAL",
        api_key=api_key,
        model_name="gpt-4"
    )

    try:
        await stagehand.init()
        page = stagehand.page

        # Step 1: Navigate to login page
        print("📍 Navigating to login page...")
        await page.goto("https://datainsight-v2.ai.ittenv.in/login")

        # Step 2: Use Stagehand AI to login
        print("🤖 Using AI to fill username...")
        await page.act(f"fill the username field with '{username}'")

        print("🤖 Using AI to fill password...")
        await page.act(f"fill the password field with '{password}'")

        print("🤖 Using AI to click login button...")
        await page.act("click the login button")

        # Step 3: Wait for login and check for "Starter Project"
        print("⏳ Waiting for login to complete...")
        await asyncio.sleep(5)

        print("🤖 Using AI to check for 'Starter Project' in left menu...")
        result = await page.extract("check if there is 'Starter Project' text in the left navigation menu")

        current_url = page.url
        print(f"📍 Current URL: {current_url}")

        # Take screenshot for verification
        await page.screenshot(path="stagehand_test_result.png")
        print("📸 Screenshot saved: stagehand_test_result.png")

        # Evaluate success
        if "Starter Project" in str(result) or "starter project" in str(result).lower():
            print("✅ SUCCESS: Found 'Starter Project' in dashboard!")
            print("✅ Stagehand successfully logged in and navigated to correct page")
            return True
        else:
            print(f"❌ FAIL: 'Starter Project' not found. AI extracted: {result}")
            print("❌ Either login failed or navigation incorrect")
            return False

    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        return False
    finally:
        await stagehand.close()

async def main():
    """Main function"""
    print("Stagehand Evaluation Test")
    print("Testing AI-powered login automation")
    print("=" * 50)

    success = await test_stagehand_login()

    print("=" * 50)
    if success:
        print("🎉 STAGEHAND EVALUATION: PASSED")
        print("✅ AI successfully automated login flow")
        print("✅ Natural language instructions worked")
        print("✅ Stagehand is suitable for DataInsight automation")
    else:
        print("❌ STAGEHAND EVALUATION: FAILED")
        print("❌ AI automation did not work as expected")
        print("❌ May need different approach or credentials")

    return success

if __name__ == "__main__":
    result = asyncio.run(main())