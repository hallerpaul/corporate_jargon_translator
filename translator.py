import os
import requests
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv('GOOGLE_API_KEY')

if not api_key:
    raise ValueError("No API Key found. Did you set it in your .env file?")

client = genai.Client(api_key=api_key)
jargon_api_url = "https://corporatebs-generator.sameerkumar.website/"

def fetch_external_jargon():
    try:
        response = requests.get(jargon_api_url, timeout=5)
        response.raise_for_status()
        return response.json().get('phrase')
    except Exception as e:
        return f"Error fetching jargon: {e}"

def get_input_and_source():
    while True:
        choice = input('Do you have corporate jargon to translate (1) or should I fetch one (2)?\n')
        if choice == '1':
            phrase = input('What jargon needs translating?\n')
            return phrase, choice
        elif choice == '2':
            phrase = fetch_external_jargon()
            return phrase, choice
        print("Invalid selection. Please enter 1 or 2.\n")

def run_translator():
    jargon, source = get_input_and_source()
    if "Error fetching jargon" in jargon:
        print(jargon)
        return
    prompt = f'In one simple sentence, translate this corporate jargon into plain English: {jargon}'
    try:
        result = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=prompt
        )
        translated = result.text.strip()
        
        header = "CORPORATE BS DETECTED!!" if source == '1' else "RANDOM JARGON FETCHED"
        print(f"\n{header}\n{'-'*20}")
        print(f"Jargon: {jargon}")
        print(f"Translated: {translated}\n")
    except Exception as e:
        print(f"Gemini API Error: {e}")

if __name__ == "__main__":
    run_translator()
