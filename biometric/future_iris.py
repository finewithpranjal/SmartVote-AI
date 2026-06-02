"""
Placeholder for future Iris recognition module.

Implement the same interface as capture_face / face_auth so app.py can
swap biometric backends via configuration:

    def capture_iris(user_id: str) -> str | None: ...
    def verify_iris(stored_path: str, candidate_path: str) -> bool: ...

Future modules to add following the same pattern:
    - future_fingerprint.py
    - future_otp.py
    - future_blockchain.py    (vote storage)
    - future_fraud_ai.py      (anomaly detection)
"""

def capture_iris(user_id: str):
    raise NotImplementedError("Iris capture coming soon")


def verify_iris(stored_path: str, candidate_path: str) -> bool:
    raise NotImplementedError("Iris verification coming soon")
