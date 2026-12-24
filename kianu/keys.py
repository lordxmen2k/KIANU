"""Keys and signatures.

secp256k1 with ECDSA over SHA-256, because a deployment on a chain will use
that curve.  The identity is a hash of the compressed public key: the key is
the root, and nothing else has to be trusted to derive the name.
"""
import hashlib

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat

CURVE = ec.SECP256K1()
ALG = "secp256k1-sha256"
ID_PREFIX = "ki1:"
ID_LENGTH = 40


def new_keypair():
    return ec.generate_private_key(CURVE)


def private_hex(priv):
    return "%064x" % priv.private_numbers().private_value


def private_from_hex(h):
    return ec.derive_private_key(int(h, 16), CURVE)


def public_hex(priv):
    return priv.public_key().public_bytes(
        Encoding.X962, PublicFormat.CompressedPoint).hex()


def key_id(pub_hex_value):
    """The identity is the key, named by a hash of it."""
    raw = bytes.fromhex(pub_hex_value)
    return ID_PREFIX + hashlib.sha256(raw).hexdigest()[:ID_LENGTH]


def sign(priv, message):
    return priv.sign(message, ec.ECDSA(hashes.SHA256())).hex()


def verify(pub_hex_value, message, signature_hex):
    try:
        pub = ec.EllipticCurvePublicKey.from_encoded_point(
            CURVE, bytes.fromhex(pub_hex_value))
        pub.verify(bytes.fromhex(signature_hex), message,
                   ec.ECDSA(hashes.SHA256()))
        return True
    except (InvalidSignature, ValueError, TypeError):
        return False
