import hashlib
import hmac
import secrets

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

_password_hasher = PasswordHasher()


def hash_password(plain_password: str) -> str:
    """Hash a provider/admin password using Argon2id (NFR-04)."""
    return _password_hasher.hash(plain_password)


def verify_password(plain_password: str, password_hash: str) -> bool:
    """Verify a provider/admin password against its Argon2id hash."""
    try:
        return _password_hasher.verify(password_hash, plain_password)
    except VerifyMismatchError:
        return False


def generate_opaque_token(nbytes: int = 32) -> str:
    """Create a high-entropy opaque token for anonymous sessions or request tokens."""
    return secrets.token_urlsafe(nbytes)


def sign_csrf_token(session_id: str, secret: str) -> str:
    """Compute an HMAC-SHA256 CSRF token bound to the current session ID."""
    return hmac.new(secret.encode("utf-8"), session_id.encode("utf-8"), hashlib.sha256).hexdigest()


def verify_csrf_token(session_id: str, token: str, secret: str) -> bool:
    """Constant-time validation of a session-bound CSRF token."""
    expected = sign_csrf_token(session_id, secret)
    return hmac.compare_digest(expected, token)
