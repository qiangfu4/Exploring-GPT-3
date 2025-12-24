import requests
import os
import json

apiKey = os.environ.get("OPENAI_API_KEY")

headers = {
    'Content-Type': 'application/json',
    'Authorization': 'Bearer ' + apiKey
}

data = json.dumps({
    "model": "gpt-5.2",
    "messages": [
  { "role": "system", "content": "You are a helpful assistant." },
  { "role": "user", "content": "Hello!" }
]
})

# url = 'https://api.openai.com/v1/engines/davinci/completions'

url = 'https://api.openai.com/v1/chat/completions'

result = requests.post(url, headers=headers, data=data)
print(result.json())
# print(result.json()["choices"][0]["text"])

# print(json.loads(data)["prompt"] + result.json()["choices"][0]["text"])



