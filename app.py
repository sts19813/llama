import requests
import json
from db import init_db, insert_movement, get_balance

init_db()

def classify(text):

    prompt = f"""
You are a financial intent classifier.

Return ONLY raw JSON.
Do not explain.
Do not use markdown.
Do not wrap in code blocks.

Schema:
{{
  "type": "income | expense",
  "description": string,
  "amount": number
}}

User input:
{text}
"""

    r = requests.post(
        "http://127.0.0.1:8080/completion",
        json={
            "prompt": prompt,
            "temperature": 0.0,
            "max_tokens": 200
        }
    )

    output = r.json()["content"]

    print("RAW OUTPUT:")
    print(output)
    print("------")

    import re
    match = re.search(r"\{.*\}", output, re.DOTALL)

    if not match:
        raise ValueError("No JSON found in model output")

    clean_json = match.group(0)

    return json.loads(clean_json)


def main():
    while True:
        user_input = input(">> ")

        data = classify(user_input)

        insert_movement(
            data["type"],
            data["description"],
            data["amount"]
        )

        balance = get_balance()

        print(f"\n✅ Movimiento registrado")
        print(f"Tipo: {data['type']}")
        print(f"Monto: ${data['amount']}")
        print(f"Saldo actual: ${balance}\n")

if __name__ == "__main__":
    main()
