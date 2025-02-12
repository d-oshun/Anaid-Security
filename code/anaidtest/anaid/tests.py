#from django.test import TestCase

import os
from mistralai import Mistral

api_key = os.environ["b05kZB2tJnY4vZV82kxpIbbJN9XRQyMa"]
model = "mistral-large-latest"

client = Mistral(api_key=api_key)

chat_response = client.chat.complete(
    model = model,
    messages = [
        {
            "role": "user",
            "content": "What is the best French cheese?",
        },
    ]
)

print(chat_response.choices[0].message.content)
