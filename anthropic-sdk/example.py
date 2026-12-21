"""Anthropic SDK (Python) against YQI AI's Anthropic-compatible endpoint.

pip install anthropic
export YQIAI_API_KEY="sk-your-key-here"
"""
import os

import anthropic

client = anthropic.Anthropic(
    api_key=os.environ["YQIAI_API_KEY"],
    base_url="https://api.yqiai.ai",
)

msg = client.messages.create(
    model="claude-sonnet-5-5",  # exact model ID from the YQI AI console
    max_tokens=256,
    messages=[
        {"role": "user", "content": "Explain token pricing in two sentences."}
    ],
)

print(msg.content[0].text)
print("usage:", msg.usage)
