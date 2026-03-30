from flask import Flask, jsonify, render_template_string, redirect
from core.blockchain import Blockchain
from core.wallet import Wallet
import random

app = Flask(__name__)
vajra = Blockchain(difficulty=3)

# Har user ka apna wallet hoga, hum demo ke liye ek user wallet bana lete hain
user_wallet = Wallet()
USER_PUBLIC_KEY = user_wallet.get_public_key_str()

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>VajraLedger Explorer</title>
    <style>
        body { font-family: 'Segoe UI', sans-serif; background-color: #f4f7f6; margin: 0; padding: 20px; }
        .container { max-width: 1000px; margin: auto; }
        .header { background: #2c3e50; color: white; padding: 30px; border-radius: 10px; text-align: center; }
        .status-bar { background: #fff; padding: 10px; margin: 20px 0; border-radius: 5px; text-align: center; font-weight: bold; border: 2px solid #27ae60; }
        .btn-mine { background: #27ae60; color: white; border: none; padding: 15px 30px; border-radius: 5px; cursor: pointer; text-decoration: none; display: inline-block; margin-top: 10px; }
        .block-card { background: white; border-left: 10px solid #2980b9; margin: 20px 0; padding: 20px; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
        .hash-box { font-family: monospace; background: #eee; padding: 5px; font-size: 12px; word-break: break-all; }
        .sig-box { color: #8e44ad; font-size: 11px; font-style: italic; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>💎 VAJRA LEDGER EXPLORER</h1>
            <p>Identity: User_Abhi (Secured by RSA Digital Signatures)</p>
            <a href="/mine_secure" class="btn-mine">⛏️ SIGN & MINE BLOCK</a>
        </div>

        <div class="status-bar">
            {% if is_valid %}
                ✅ Chain Integrity: SECURE (All Signatures Verified)
            {% else %}
                ❌ Chain Integrity: TAMPERED (Alert!)
            {% endif %}
        </div>

        <h3>📦 Ledger Nodes</h3>
        {% for block in chain %}
        <div class="block-card">
            <h4>Block #{{ block.index }}</h4>
            <p><b>Hash:</b> <span class="hash-box">{{ block.hash }}</span></p>
            <p><b>Prev Hash:</b> <span class="hash-box">{{ block.previous_hash }}</span></p>
            <hr>
            <b>Transactions:</b>
            {% if block.transactions %}
                {% for tx in block.transactions %}
                    <div style="margin-left: 20px; border-bottom: 1px dashed #ccc;">
                        <p>From: {{ tx.sender[:30] }}... | To: {{ tx.receiver }} | Amt: {{ tx.amount }}</p>
                        <p class="sig-box">Signature: {{ tx.signature[:60] }}...</p>
                    </div>
                {% endfor %}
            {% else %}
                <p>Genesis Block (No Transactions)</p>
            {% endif %}
        </div>
        {% endfor %}
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    chain_data = [b.__dict__ for b in vajra.chain]
    valid = vajra.is_chain_valid()
    return render_template_string(HTML_TEMPLATE, chain=chain_data[::-1], length=len(vajra.chain), is_valid=valid)

@app.route('/mine_secure')
def mine_secure():
    # 1. Transaction details
    receiver = random.choice(["Gaurav", "Rahul", "Poornima_Uni"])
    amount = random.randint(10, 500)
    tx_payload = {"sender": USER_PUBLIC_KEY, "receiver": receiver, "amount": amount}
    
    # 2. Digital Signature create karna (Using Private Key)
    signature = user_wallet.sign_transaction(tx_payload)
    
    # 3. Blockchain mein add karna (Jahan verification hogi)
    # Make sure aapka blockchain.py 'add_transaction' signature leta ho
    vajra.add_transaction(USER_PUBLIC_KEY, receiver, amount, signature)
    
    # 4. Mine block
    vajra.mine()
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True, port=5000)