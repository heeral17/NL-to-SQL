

#AIzaSyBxuPoZ-it0T4ohVeTs0Zx8XL1k71S2vmo


'''
-------TO Check available models list -------------
import google.generativeai as genai
import os

# Set your key
os.environ["GOOGLE_API_KEY"] = "AIzaSyBxuPoZ-it0T4ohVeTs0Zx8XL1k71S2vmo"
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

# List the models
print("--- Available Models ---")
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(m.name)
'''

# --- Available Models ---
# models/gemini-2.5-flash
# models/gemini-2.5-pro
# models/gemini-2.0-flash
# models/gemini-2.0-flash-001
# models/gemini-2.0-flash-lite-001
# models/gemini-2.0-flash-lite
# models/gemini-2.5-flash-preview-tts
# models/gemini-2.5-pro-preview-tts
# models/gemma-3-1b-it
# models/gemma-3-4b-it
# models/gemma-3-12b-it
# models/gemma-3-27b-it
# models/gemma-3n-e4b-it
# models/gemma-3n-e2b-it
# models/gemma-4-26b-a4b-it
# models/gemma-4-31b-it
# models/gemini-flash-latest
# models/gemini-flash-lite-latest
# models/gemini-pro-latest
# models/gemini-2.5-flash-lite
# models/gemini-2.5-flash-image
# models/gemini-3-pro-preview
# models/gemini-3-flash-preview
# models/gemini-3.1-pro-preview
# models/gemini-3.1-pro-preview-customtools
# models/gemini-3.1-flash-lite-preview
# models/gemini-3-pro-image-preview
# models/nano-banana-pro-preview
# models/gemini-3.1-flash-image-preview
# models/lyria-3-clip-preview
# models/lyria-3-pro-preview
# models/gemini-3.1-flash-tts-preview
# models/gemini-robotics-er-1.5-preview
# models/gemini-robotics-er-1.6-preview
# models/gemini-2.5-computer-use-preview-10-2025
# models/deep-research-max-preview-04-2026
# models/deep-research-preview-04-2026
# models/deep-research-pro-preview-12-2025



import sqlite3
import os
import time
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from langchain_google_genai import ChatGoogleGenerativeAI

# 1. Create the database (Filing Cabinet)
connection = sqlite3.connect('grocery_store.db')
cursor = connection.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS inventory 
                  (id INTEGER PRIMARY KEY, item_name TEXT UNIQUE, price REAL, stock_count INTEGER)''')

# Put in fresh data (using IGNORE so we don't get duplicates if you run it twice)
cursor.execute("INSERT OR IGNORE INTO inventory (id, item_name, price, stock_count) VALUES (1, 'Apples', 0.50, 100)")
cursor.execute("INSERT OR IGNORE INTO inventory (id, item_name, price, stock_count) VALUES (2, 'Bread', 2.00, 20)")
cursor.execute("INSERT OR IGNORE INTO inventory (id, item_name, price, stock_count) VALUES (3, 'Milk', 1.50, 15)")
connection.commit()
connection.close()

db = SQLDatabase.from_uri("sqlite:///grocery_store.db")   

# Replace the XXXXX with your real key from Google AI Studio     

os.environ["GOOGLE_API_KEY"] = "" 

# 3. Create the Brain (Try 'gemini-1.5-flash' or 'gemini-pro')
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

# 4. Create the Messenger (The Agent)
agent_executor = create_sql_agent(llm, db=db, verbose=False)

# 5. Ask the question!
user_question = "How many apples are in the store?"

attempts = 0
max_attempts = 3

while attempts < max_attempts:
   try:
        print(f"\n🔄 Attempt {attempts + 1}: Asking AI...")
        
        # We use invoke to ask the question
        response = agent_executor.invoke({"input": user_question})

        # The AI brings back the answer!
        print("\n✅ FINAL ANSWER:", response["output"])
        break
        
   except Exception as e:
        print(f"❌ ERROR: {e}")
        attempts += 1
        print(f"Waiting 10 seconds before retrying...")
        time.sleep(10) # This prevents the 429 error!
        # If it fails, we tell the next attempt to try harder!


