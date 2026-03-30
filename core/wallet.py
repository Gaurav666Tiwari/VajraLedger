from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization

class Wallet:
    def __init__(self):
        # Private Key generate karna (Secret)
        self.private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        # Public Key generate karna (Identity)
        self.public_key = self.private_key.public_key()

    def sign_transaction(self, transaction_data):
        """Transaction data ko Private Key se sign karna"""
        message = str(transaction_data).encode()
        signature = self.private_key.sign(
            message,
            padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
            hashes.SHA256()
        )
        return signature.hex() # Signature ko readable hex mein convert karna

    @staticmethod
    def verify_signature(public_key_ser, signature_hex, transaction_data):
        """Public Key se signature check karna"""
        try:
            # Serialized Public Key ko wapas object mein badalna
            public_key = serialization.load_pem_public_key(public_key_ser.encode())
            message = str(transaction_data).encode()
            public_key.verify(
                bytes.fromhex(signature_hex),
                message,
                padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
                hashes.SHA256()
            )
            return True
        except Exception:
            return False

    def get_public_key_str(self):
        """Public Key ko text format mein nikalna (Sharing ke liye)"""
        return self.public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        ).decode()