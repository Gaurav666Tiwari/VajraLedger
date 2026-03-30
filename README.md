# 💎 VajraLedger: Secure Decentralized Blockchain Protocol

VajraLedger is a high-security, custom-built blockchain system developed to demonstrate the core principles of Distributed Ledger Technology (DLT). This project focuses on data integrity, transaction authentication, and persistence.

## 🚀 Key Features

* **Proof of Work (PoW) Consensus:** Implements a mining algorithm using SHA-256 hashing with adjustable difficulty levels.
* **Digital Signatures (RSA):** Every transaction is signed using an RSA private key and verified using a public key to ensure authenticity and prevent identity theft.
* **Data Persistence:** Integrates a JSON-based local storage system to ensure the ledger remains intact even after the server restarts.
* **Web Explorer Dashboard:** A Flask-powered real-time dashboard to visualize blocks, hashes, and transaction details.
* **Tamper Detection:** Built-in validation logic to check for chain integrity and alert the user if data is manipulated.

## 🛠️ Tech Stack

* **Language:** Python 3.11
* **Framework:** Flask (Web Interface)
* **Cryptography:** RSA Asymmetric Encryption (using `cryptography` library)
* **Database:** JSON Persistence

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Gaurav666Tiwari/VajraLedger.git](https://github.com/Gaurav666Tiwari/VajraLedger.git)
   cd VajraLedger
Install dependencies:

Bash
pip install flask cryptography
Run the application:

Bash
python app.py
Access the Dashboard:
Open http://127.0.0.1:5000 in your web browser.

🛡️ Security Logic
This blockchain ensures security through a three-layer verification process:

Hashing: SHA-256 for block identity.

Linking: Each block contains the hash of the previous block.

Signing: Only the wallet owner can authorize transactions via private keys.
