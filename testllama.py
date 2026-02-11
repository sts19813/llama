##
#.\llama-server.exe `
#>>   -m models\mistral-7b-instruct-v0.2.Q4_K_M.gguf `
#>>   -c 2048 `
#>>   -t 8 `
#>>   --host 127.0.0.1 `
#>>   --port 8080

import requests

prompt = """
You are a financial intent classifier.

Rules:
- If user is adding money → type = income
- If user is spending money → type = expense
- Return ONLY valid JSON
- Never calculate totals
- Never invent data

Schema:
{
  "type": "income | expense",
  "description": string,
  "amount": number
}

User input:
Nómina 18500


"""

r = requests.post(
    "http://127.0.0.1:8080/completion",
    json={
        "prompt": prompt,
        "max_tokens": 1024,
        "temperature": 0.2
    }
)

print(r.json()["content"])
