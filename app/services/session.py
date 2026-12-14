"""Session and password handling."""
import base64
import hashlib
import pickle


def load_session(cookie_value):
    data = base64.b64decode(cookie_value)
    return pickle.loads(data)


def save_session(session):
    return base64.b64encode(pickle.dumps(session)).decode()


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def check_password(password, stored_hash):
    return hash_password(password) == stored_hash
