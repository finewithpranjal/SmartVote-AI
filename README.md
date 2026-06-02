# ✨ SmartVote: AI Biometric Voting Ecosystem

An enterprise-grade, browser-based digital voting platform featuring real-time facial recognition, strict cross-referencing fraud prevention, and a premium Neumorphic/Glassmorphism UI.

> **⚠️ Disclaimer:** For demonstration and testing purposes only. This system uses mock data logic. Please use randomly generated 12-digit numbers and 10-character alphanumeric strings for testing. Do not use real government IDs.

## 🚀 Key Upgrades in Version 4.0
* **In-Browser WebRTC Biometrics:** Replaced clunky Python OpenCV pop-up windows with seamless, inline HTML5 `<video>` camera streams.
* **Apple-Grade UI/UX:** Built entirely with custom CSS featuring a "Dynamic Island" glassmorphism navbar, tactile skeuomorphic buttons, and unified toggle pills.
* **Smart Fraud Detection Engine:** Advanced cross-referencing logic that prevents multi-voting, identity theft, and cross-document mismatching (checks if a face is already tied to different data, or if data is tied to a different face).
* **Live Admin Control Center:** "Bento Box" styled dashboard with real-time tallying, live pulse status indicators, and session termination controls.

## 🛠️ Tech Stack
* **Backend:** Python 3.10+, Flask, SQLite
* **AI & Computer Vision:** OpenCV, `face_recognition` (dlib), Numpy, Base64 image parsing
* **Frontend:** HTML5, Modern CSS3 (SaaS Grid, Back-drop filters), Vanilla JavaScript, WebRTC API

## 📂 Project Structure

```text
Voting-System/
├── app.py                 # Core routing, AI processing, and DB logic
├── database.db            # SQLite database (auto-generated)
├── requirements.txt       # Python dependencies
├── templates/
│   ├── layout.html        # Master template (Glassmorphism Navbar & Grid)
│   ├── index.html         # Landing page
│   ├── register.html      # Step 1: Biometric Identity Registration
│   ├── login.html         # Step 2: Voter Authentication
│   ├── vote.html          # Step 3: Secure Ballot & Face Verification
│   └── admin.html         # Mission Control Dashboard
└── static/                # (Optional) Future static assets