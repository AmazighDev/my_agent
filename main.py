import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import json

# 1. Load your API key safely from environment variables
load_dotenv()

def generate_pet_names(animal_type: str) -> str:
    """Generates 5 cool names based on the provided animal type."""
    # 2. Correct class initialization using the supported gemini-3.6-flash model
    llm = ChatGoogleGenerativeAI(model="gemini-3.6-flash")
    
    prompt = f"I have a {animal_type} pet and I want a cool name for it. Suggest me five cool names for my pet with brief descriptions of their vibe."
    
    # 3. Modern invocation syntax
    response = llm.invoke(prompt)
    
    # 4. Extract only the clean text body string
    return response.content

if __name__ == "__main__":
    print("🐾 Welcome to the AI Pet Name Generator! 🐾\n")
    
    # 5. Interactive loop so you don't have to keep restarting the script
    while True:
        user_input = input("Enter an animal type (e.g., dog, cat, dragon) or type 'exit' to quit: ").strip()
        
        if user_input.lower() == 'exit':
            print("Goodbye! Enjoy your new pet names! 👋")
            break
            
        if not user_input:
            print("Please enter a valid animal name.\n")
            continue
            
        print(f"\n🔮 Brainstorming awesome names for a '{user_input}'...")
        try:
            results = generate_pet_names(user_input)
                        

            # Your raw API output array
            #raw_data = [{'type': 'text', 'text': 'Here are five cool names for your pet dragon...', 'extras': {'signature': 'EqwdC...'}}]

            # 1. Grab just the textual list string (ignoring 'extras' and 'signature')
            clean_text = results[0]['text']

            # 2. Structure it cleanly into a Python dictionary
            json_structure = {
                "status": "success",
                "animal_type": user_input,
                "ai_response": clean_text
            }

            # 3. Convert it into a clean, readable JSON string (indent=4 makes it beautiful)
            beautiful_json = json.dumps(json_structure, indent=4)

            print(beautiful_json)

            print("\n" + "="*40)
            #print(results)
            print("="*40 + "\n")
        except Exception as e:
            print(f"❌ An error occurred: {e}\n")
