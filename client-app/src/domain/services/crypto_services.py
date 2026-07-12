from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from typing import Tuple
import os

def generate_dh_keys() -> Tuple[ec.EllipticCurvePrivateKey, bytes]:
    """
    Generates a private key for a device and his public lock in bytes.
    """
    private_key = ec.generate_private_key(ec.SECP256R1())
    public_key = private_key.public_key()

    from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat
    bytes_lock = public_key.public_bytes(Encoding.X962, PublicFormat.UncompressedPoint)
    
    return private_key, bytes_lock

def calculate_private_key(local_private_key: ec.EllipticCurvePrivateKey, received_bytes_lock: bytes) -> bytes:
    """
    Joins the private key with the lock from the other user to calculate the private key.
    """
    received_lock = ec.EllipticCurvePublicKey.from_encoded_point(ec.SECP256R1(), received_bytes_lock)

    temp_key = local_private_key.exchange(ec.ECDH(), received_lock)

    symmetric_key = HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=None,
            info=b"rodentia-e2ee-key"
            ).derive(temp_key)

    return symmetric_key

def encrypt_data(clean_data: bytes, symmetric_key: bytes) -> bytes:
    """
    Ciphers any bytes block (text, images, documents...) using the symmetric_key
    """
    iv = os.urandom(12)

    cipher = Cipher(
            algorithms.AES(symmetric_key),
            modes.GCM(iv)
            ).encryptor()

    encrypted_data = cipher.update(clean_data) + cipher.finalize()

    return iv + cipher.tag + encrypted_data

def decrypt_data(encrypted_bytes: bytes, symmetric_key: bytes) -> bytes:
    """
    Undo the cipher and return the original bytes.
    """

    iv = encrypted_bytes[:12]
    tag = encrypted_bytes[12:28]
    encrypted_data = encrypted_bytes[28:]

    decipher = Cipher(
            algorithms.AES(symmetric_key),
            modes.GCM(iv, tag)
            ).decryptor()

    return decipher.update(encrypted_data) + decipher.finalize()
