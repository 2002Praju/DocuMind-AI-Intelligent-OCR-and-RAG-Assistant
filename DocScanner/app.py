import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

api_key= os.environ["MISTRAL_API_KEY"]
model ="mistral-large-latest"

client = OpenAI(
    base_url="https://api.mistral.ai/v1",
    api_key=api_key
)

chat_response = client.chat.completions.create(
    model=model,
    messages =[
        {"role": "user",
         "content":"What is mistral AI endpoints"}
    ]
)

print(chat_response.choices[0].message.content)