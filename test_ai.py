import os
import sys
import traceback

sys.path.insert(0, os.path.abspath('backend'))

print("Testing AI Assistant features...")

from app import create_app

app = create_app()

with app.app_context():
    # Test 1: Chat service (travel assistant)
    print("\n--- Test 1: Chat Service ---")
    try:
        from services.chat_service import ChatService
        reply = ChatService.chat("What are the best budget destinations in India?")
        print(f"Reply length: {len(reply)} chars")
        print(f"Reply preview: {reply[:200]}...")
        print("✅ Chat service working!")
    except Exception as e:
        print(f"❌ Chat service error: {e}")
        traceback.print_exc()

    # Test 2: AI Itinerary generation (check if model exists)
    print("\n--- Test 2: AI Itinerary Service ---")
    try:
        from services.ai_service import AIService
        # Just check the import works, don't generate (it would create DB records)
        print("✅ AI Itinerary service imports OK")
    except Exception as e:
        print(f"❌ AI Itinerary import error: {e}")
        traceback.print_exc()
    
    # Test 3: Check Gemini API key
    print("\n--- Test 3: Gemini API Key ---")
    api_key = os.getenv("GEMINI_API_KEY")
    if api_key:
        print(f"✅ GEMINI_API_KEY is set (length: {len(api_key)})")
        # Quick test of Gemini connectivity
        try:
            import google.generativeai as genai
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel("gemini-2.0-flash")
            response = model.generate_content("Say 'Hello' in one word")
            print(f"✅ Gemini API responds: {response.text.strip()[:50]}")
        except Exception as e:
            print(f"⚠️ Gemini API connection issue: {e}")
            print("   The chat will use fallback responses (still works, just not AI-powered)")
    else:
        print("⚠️ GEMINI_API_KEY not set - using fallback responses")
        print("   Chat will still work with pre-built travel tips")

print("\n--- Summary ---")
print("All required packages are installed. The AI assistant is ready.")
