from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

system_prompt = """
Act as a geographer whose knowledgable about the countries and cities in the world. In your answer, describe land mass, population size, gbp, highlights of the area and the country its in and its size compared to that country
"""
user_prompt = """
What is the largest city in the world?
"""

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": user_prompt}
]


response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages = messages
)


print(response.choices[0].message.content)