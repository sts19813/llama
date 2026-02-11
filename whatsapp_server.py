from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from app import classify
from db import insert_movement, get_balance

app = Flask(__name__)

@app.route("/whatsapp", methods=["POST"])
def whatsapp():
    incoming_msg = request.form.get("Body")

    try:
        data = classify(incoming_msg)

        insert_movement(
            data["type"],
            data["description"],
            data["amount"]
        )

        balance = get_balance()

        response_text = f"""✅ Movimiento registrado

Tipo: {data['type']}
Monto: ${data['amount']}
Saldo actual: ${balance}
"""

    except Exception as e:
        response_text = "⚠️ No pude procesar el mensaje. Intenta de nuevo."

    resp = MessagingResponse()
    resp.message(response_text)

    return str(resp)

if __name__ == "__main__":
    app.run(port=5000)
