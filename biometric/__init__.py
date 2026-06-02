"""
Biometric package.

Modular biometric authentication. Each backend (face, iris, fingerprint, ...)
exposes the same interface so it can be swapped via configuration.

    capture(user_id) -> str        # returns saved file path
    verify(user_id, stored_path) -> bool
"""
