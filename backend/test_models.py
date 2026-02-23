import asyncio
import httpx
import os
from dotenv import load_dotenv

load_dotenv()

async def test_model(model_name):
    api_key = os.getenv("OPENROUTER_API_KEY")
    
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
                print(f"✅ {model_name}: Working")
                return True
            else:
                print(f"❌ {model_name}: Failed - {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ {model_name}: Error - {str(e)[:50]}")
            return False

async def main():
    models = [
        "google/gemma-2-9b-it:free",
        "microsoft/phi-3-mini-128k-instruct:free", 
        "meta-llama/llama-3.2-3b-instruct:free",
        "deepseek/deepseek-chat-v3-0324:free",
        "mistralai/mistral-7b-instruct:free",
        "qwen/qwen2.5-7b-instruct:free",
        "cognitivecomputations/dolphin-mixtral-8x7b:free"
    ]
    
    print("Testing OpenRouter free models...\n")
    
    for model in models:
        await test_model(model)
        await asyncio.sleep(1)  # Rate limiting
    
    print("\n✅ Update your .env file with a working model")

if __name__ == "__main__":
    asyncio.run(main())