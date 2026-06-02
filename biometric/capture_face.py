import os
import cv2
import time
import sys

FACES_DIR = os.path.join(os.path.dirname(__file__), "..", "faces")
os.makedirs(FACES_DIR, exist_ok=True)

def capture_face(user_id: str) -> str | None:
    # 1. Force kill any existing camera process by index
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Camera not accessible!")
        return None

    try:
        # Give hardware time to initialize
        time.sleep(1.5)
        
        # Read a single high-quality frame
        ret, frame = cap.read()
        
        if ret:
            ts = int(time.time()) # Unique timestamp
            saved_path = os.path.join(FACES_DIR, f"{user_id}_{ts}.jpg")
            cv2.imwrite(saved_path, frame)
            return os.path.abspath(saved_path)
        else:
            return None
            
    except Exception as e:
        print(f"Error: {e}")
        return None
        
    finally:
        # THE MOST IMPORTANT PART: Release hardware and kill all windows
        cap.release()
        cv2.destroyAllWindows()
        