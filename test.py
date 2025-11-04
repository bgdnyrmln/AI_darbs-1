import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

try:
    x = input("Hello, how many keywords u want to highlight (enter a number): ")
    with open("test.txt", "r") as file:
        text = file.read()
except:
    print("Error occured")




client = OpenAI( 
    base_url = os.getenv("BASE_URL"),    
    api_key = os.getenv("HF_TOKEN"),
)

response = client.responses.create(
    model = os.getenv("MODEL_URL"),
    input = "highlight " + x + " keywords from this text and give me 4 test questions(with 4 answer variants) abt this text: " + text,
)

print(response.output_text)
