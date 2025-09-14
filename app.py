from flask import Flask, render_template, request, jsonify
import random
import datetime
from database import init_db, insert_transaction, get_transactions

app = Flask(__name__)

# Initialize DB
init_db()

@app.route('/')
def index():
    transactions = get_transactions()
    return render_template("index.html", transactions=transactions)

@app.route('/create_payment', methods=['POST'])
def create_payment():
    data = request.get_json()
    amount = data.get("amount")

    # Fake Order ID
    order_id = f"ORD{random.randint(1000, 9999)}"

    # Simulate webhook callback
    status = random.choice(["success", "failed"])
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Insert into DB and get transaction ID
    txn_id = insert_transaction(order_id, status, amount, timestamp)

    return jsonify({
        "id": txn_id,
        "order_id": order_id,
        "status": status,
        "amount": amount,
        "timestamp": timestamp
    })

if __name__ == "__main__":
    app.run(debug=True)
