import sys
import os
sys.path.append(os.getcwd())
from core.blockchain import Blockchain

def run_test():
    vajra = Blockchain(difficulty=2)
    
    # 1. Normal Transactions
    print("\n[+] Adding Transactions...")
    vajra.add_transaction("Gaurav", "Abhi", 100)
    vajra.mine()
    
    # 2. Check Validity (Pehle sab sahi hoga)
    print(f"\n❓ Kya chain sahi hai? {'✅ Haan' if vajra.is_chain_valid() else '❌ Nahi'}")

    # 3. AB MAZA AAYEGA: HACKING ATTEMPT! 😈
    print("\n[!] HACKER ALERT: Block 1 ka data badalne ki koshish...")
    # Hacker ne '100' ko '5000' kar diya
    vajra.chain[1].transactions[0]['amount'] = 5000 
    
    # 4. Final Check
    print(f"❓ Hacking ke baad chain valid hai? {'✅ Haan' if vajra.is_chain_valid() else '❌ NAILED IT! DATA TAMPERED!'}")

if __name__ == "__main__":
    run_test()