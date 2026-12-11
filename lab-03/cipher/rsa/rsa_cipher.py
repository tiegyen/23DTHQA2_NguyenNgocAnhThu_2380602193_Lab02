import rsa 
import os

class RSACipher:
    def __init__(self):
        self.key_folder = os.path.join("cipher", "rsa", "keys")
        
        if not os.path.exists(self.key_folder):
            os.makedirs(self.key_folder)
            
        self.private_key_path = os.path.join(self.key_folder, "privateKey.pem")
        self.public_key_path = os.path.join(self.key_folder, "publicKey.pem")
    def generate_keys(self):
        public_key, private_key = rsa.newkeys(1024)
        
        with open(self.public_key_path, "wb") as f:
            f.write(public_key.save_pkcs1())
            
        with open(self.private_key_path, "wb") as f:
            f.write(private_key.save_pkcs1())
            
    def load_keys(self):
        with open(self.private_key_path, "rb") as f:
            private_key = rsa.PrivateKey.load_pkcs1(f.read())
            
        with open(self.public_key_path, "rb") as f:
            public_key = rsa.PublicKey.load_pkcs1(f.read())
            
        return private_key, public_key

    def encrypt(self, message, key):
        message_bytes = message.encode("utf-8")
        encrypted_message = rsa.encrypt(message_bytes, key)
        
        return encrypted_message
    
    def decrypt(self, ciphertext, key):
        decrypted_message = rsa.decrypt(ciphertext, key)
        
        return decrypted_message.decode("utf-8")
    
    def sign(self, message, key):
        message_bytes = message.encode("utf-8")

        signature = rsa.sign(message_bytes, key, "SHA-256")
        
        return signature
    
    def verify(self, message, signature, key):
        message_bytes = message.encode("utf-8")
        
        try:
            rsa.verify(message_bytes, signature, key)
            return True
        except rsa.VerificationError:
            return False
    
    
        
    
    
    
            