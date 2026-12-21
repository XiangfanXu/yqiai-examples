"""OpenAI SDK (Python) against YQI AI's OpenAI-compatible endpoint.

pip install openai
export YQIAI_API_KEY="sk-your-key-here"
"""
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["YQIAI_API_KEY"],
    base_url="https://api.yqiai.ai/v1",
)

resp = client.chat.completions.create(
    model="claude-sonnet-5-5",  # exact model ID from the YQI AI console
    messages=[
        {"role": "system", "content": "You are a concise assistant."},
        {"role": "user", "content": "Explain token pricing in two sentences."},
    ],
)

print(resp.choices[0].message.content)
print("usage:", resp.usage)
