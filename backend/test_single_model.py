import asyncio
import httpx
import os
from dotenv import load_dotenv

load_dotenv()

async def test_model(model_name):
    api_key = os.getenv("OPENROUTER_API_KEY")
    
    print(f"\n🔍 Testing: {model_name}")
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                    "HTTP-Referer": "http://localhost:8000",
                },
                json={
                    "model": model_name,
                    "messages": [
                        {"role": "user", "content": "Say hello in one word"}
                    ],
                    "max_tokens": 10
                },
                timeout=10.0
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ SUCCESS: {data['choices'][0]['message']['content']}")
                return True
            elif response.status_code == 429:
                print(f"⏳ Rate limited (429) - means it's working but busy! Try again in a few seconds")
                return True  # Treat rate limit as "working"
            else:
                print(f"❌ Failed: {response.status_code}")
                print(f"   Response: {response.text[:200]}")
                return False
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            return False

async def main():
    # Updated list of confirmed free models (Feb 2026)
    models = [
        "arcee-ai/trinity-large-preview:free",
        "stepfun/step-3.5-flash:free",
        "z-ai/glm-4.5-air:free",
        "nvidia/nemotron-3-nano-30b:free",
        "google/gemma-3-27b-it:free",
        "deepseek/deepseek-r1-0528:free",
    ]
    
    print("Testing OpenRouter free models (February 2026)...\n")
    
    working_models = []
    for model in models:
        if await test_model(model):
            working_models.append(model)
        await asyncio.sleep(2)  # Rate limiting between tests
    
    print("\n" + "="*50)
    print("✅ WORKING MODELS SUMMARY")
    print("="*50)
    for model in working_models:
        print(f"✅ {model}")
    
    print("\n📝 Update your .env with one of these working models")

if __name__ == "__main__":
    asyncio.run(main())