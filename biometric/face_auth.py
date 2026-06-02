"""
Face verification using the face_recognition library (dlib under the hood).
"""
import os
import face_recognition


def verify_face(stored_path: str, candidate_path: str, tolerance: float = 0.5) -> bool:
    if not stored_path or not os.path.exists(stored_path):
        raise FileNotFoundError("stored face missing")
    if not candidate_path or not os.path.exists(candidate_path):
        return False

    stored_img = face_recognition.load_image_file(stored_path)
    candidate_img = face_recognition.load_image_file(candidate_path)

    stored_enc = face_recognition.face_encodings(stored_img)
    candidate_enc = face_recognition.face_encodings(candidate_img)

    if not stored_enc or not candidate_enc:
        return False

    result = face_recognition.compare_faces(
        [stored_enc[0]], candidate_enc[0], tolerance=tolerance
    )
    return bool(result[0])
