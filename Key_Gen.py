import os
import ecdsa
import hashlib

# Step 1: Generate a private key (32 random bytes)
private_key_bytes = os.urandom(32)
private_key = '0x' + private_key_bytes.hex()
print("Private Key:", private_key)

# Step 2: Generate the public key
sk = ecdsa.SigningKey.from_string(private_key_bytes, curve=ecdsa.SECP256k1)
vk = sk.verifying_key
public_key_bytes = b'\x04' + vk.to_string()

# Step 3: Hash the public key with Keccak-256
keccak_hash = hashlib.new('sha3_256', public_key_bytes[1:]).digest()

# Step 4: Take last 20 bytes for the wallet address
wallet_address = '0x' + keccak_hash[-20:].hex()
print("Wallet Address:", wallet_address)
