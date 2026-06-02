# Secure Smart Voting System (Facial Recognition) — Prototype

A college-level prototype of a bilingual (English / हिन्दी) government-style
secure voting portal using **Flask + SQLite + OpenCV + face_recognition**.

> ⚠️ Demonstration only. No real Aadhaar / EPIC integration. Use random 12-digit
> numbers for testing.

## Features

- Aadhaar + EPIC registration (uniqueness enforced)
- Webcam face capture (OpenCV)
- Face verification with `face_recognition` (dlib)
- Re-register face on failure
- Duplicate vote prevention
- Party selection (Party A / B / C / Independent)
- Admin dashboard with party-wise stats
- Bilingual UI (English / Hindi toggle)
- Modular architecture — `biometric/` is ready for future Iris / Fingerprint modules

## Project structure

```
Voting-System/
├── app.py
├── database.db          (auto-created)
├── biometric/
│   ├── __init__.py
│   ├── capture_face.py  # OpenCV webcam capture
│   ├── face_auth.py     # face_recognition compare
│   └── future_iris.py   # placeholder for future biometric module
├── faces/               # captured face images
├── templates/
│   ├── layout.html
│   ├── index.html
│   ├── register.html
│   ├── vote.html
│   ├── success.html
│   ├── error.html
│   └── admin.html
├── static/
│   ├── css/style.css
│   ├── js/app.js
│   └── images/
└── requirements.txt
```

## Setup

```bash
# 1. Create venv (Python 3.10/3.11 recommended)
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

# 2. Install system deps for dlib / face_recognition
#    macOS:   brew install cmake
#    Ubuntu:  sudo apt-get install -y build-essential cmake libopenblas-dev liblapack-dev libx11-dev
#    Windows: install Visual Studio Build Tools + CMake

# 3. Install Python deps
pip install -r requirements.txt

# 4. Run
python app.py
# open http://127.0.0.1:5000
```

## Demo walkthrough

1. Open `/` → click **Register / पंजीकरण करें**
2. Use any 12-digit Aadhaar (e.g. `123456789012`) and any 10-char EPIC (`ABC1234567`)
3. You're redirected to `/vote`
4. Pick a party → click **Verify Face & Vote** → webcam opens (a window pops up;
   press `SPACE` to capture, `ESC` to cancel)
5. First time: face is saved. Subsequent votes: face must match.
6. Visit `/admin` for stats.

## Test Aadhaar numbers

```
123456789012
234567890123
345678901234
```

## Future scalability

The `biometric/` package is designed so you can drop in new auth modules:
- `future_iris.py` — Iris recognition
- `future_fingerprint.py` — Fingerprint
- `future_otp.py` — OTP
- `future_blockchain.py` — Vote storage on chain
- `future_fraud_ai.py` — AI fraud detection

Each module exposes the same `verify(user_id) -> bool` interface so `app.py`
can plug them in via the `BIOMETRIC_BACKEND` config.
