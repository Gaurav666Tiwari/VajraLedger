import json
import os
import time
from core.block import Block

class Blockchain:
    def __init__(self, difficulty=2):
        self.chain = []
        self.unconfirmed_transactions = []
        self.difficulty = difficulty
        self.file_path = "vajra_ledger.json" # Aapka permanent data yahan save hoga
        
        # Check karna ki pehle se koi ledger file hai ya nahi
        if os.path.exists(self.file_path):
            self.load_from_disk()
        else:
            self.create_genesis_block()

    def create_genesis_block(self):
        """Blockchain ka sabse pehla block (Foundation)"""
        genesis = Block(0, [], "0")
        self.chain.append(genesis)
        self.save_to_disk()

    @property
    def last_block(self):
        """Hamesha chain ka sabse aakhri block return karega"""
        return self.chain[-1]

    def add_transaction(self, sender_public_key, receiver, amount, signature):
        """
        Nayi transaction tabhi add hogi jab Wallet se signature verify hoga.
        MCA Level Security: RSA Verification
        """
        transaction_data = {
            "sender": sender_public_key,
            "receiver": receiver,
            "amount": amount
        }
        
        # Digital Signature Verify karna
        from core.wallet import Wallet
        if Wallet.verify_signature(sender_public_key, signature, transaction_data):
            self.unconfirmed_transactions.append({
                **transaction_data,
                "signature": signature,
                "timestamp": time.time()
            })
            return True
        else:
            print("❌ Invalid Signature! Transaction Rejected.")
            return False

    def mine(self):
        """Proof of Work mining algorithm"""
        if not self.unconfirmed_transactions:
            return False

        new_block = Block(
            index=self.last_block.index + 1,
            transactions=self.unconfirmed_transactions,
            previous_hash=self.last_block.hash
        )

        # Mining Loop: Hash tab tak change karo jab tak zeros match na ho jayein
        while not new_block.hash.startswith('0' * self.difficulty):
            new_block.nonce += 1
            new_block.hash = new_block.generate_hash()

        print(f"✅ Block #{new_block.index} Mined! Hash: {new_block.hash}")
        self.chain.append(new_block)
        self.unconfirmed_transactions = []
        self.save_to_disk() # Permanent save
        return new_block

    def is_chain_valid(self):
        """Security Check: Kya kisi ne chain ya data ke saath ched-chad ki hai?"""
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            prev = self.chain[i-1]

            # 1. Check data integrity (Hash check)
            if current.hash != current.generate_hash():
                return False

            # 2. Check chain linking (Previous hash check)
            if current.previous_hash != prev.hash:
                return False
        return True

    def save_to_disk(self):
        """Memory se nikaal kar file mein permanent save karna"""
        data = [block.__dict__ for block in self.chain]
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=4)

    def load_from_disk(self):
        """File se purana data wapas objects mein load karna"""
        with open(self.file_path, "r") as f:
            data = json.load(f)
            for b in data:
                block = Block(b['index'], b['transactions'], b['previous_hash'], b['nonce'], b['timestamp'])
                block.hash = b['hash']
                self.chain.append(block)