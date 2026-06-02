"""
Smart Voting System 4.0 - Master Validation Logic
================================================
Flask + SQLite + Face Recognition + Base64 + Smart Fraud Detection
"""
import os
import cv2
import sqlite3
import json
import base64
import numpy as np
import face_recognition
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, session

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")
app = Flask(__name__)
app.secret_key = "enterprise-secret-change-me"
PARTIES = ["Party A", "Party B", "Party C", "Independent"]

# ---------------------------------------------------------------------------
# DB & AI Helpers
# ---------------------------------------------------------------------------
class get_db:
    def __enter__(self):
        self.conn = sqlite3.connect(DB_PATH)
        self.conn.row_factory = sqlite3.Row
        return self.conn
    def __exit__(self, exc_type, exc_val, traceback):
        if exc_type is None:
            self.conn.commit()
        else:
            self.conn.rollback()
        self.conn.close()

def extract_face_encoding(image_path):
    try:
        img = cv2.imread(image_path)
        if img is None: return None
        rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        strict_8bit_img = np.ascontiguousarray(rgb_img, dtype=np.uint8)
        encodings = face_recognition.face_encodings(strict_8bit_img)
        if len(encodings) > 0: return encodings[0]
        return None
    except Exception as e:
        print(f"Error in Face Encoding: {e}")
        return None

def check_fraud_face(new_encoding, tolerance=0.5):
    with get_db() as conn:
        users = conn.execute("SELECT id, face_encoding FROM users").fetchall()
        for u in users:
            saved_encoding = np.array(json.loads(u["face_encoding"]))
            match = face_recognition.compare_faces([saved_encoding], new_encoding, tolerance=tolerance)[0]
            if match: return True
    return False

# ---------------------------------------------------------------------------
# Routes 
# ---------------------------------------------------------------------------
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        aadhaar = request.form.get("aadhaar", "").strip()
        epic_no = request.form.get("epic", "").strip().upper()  # FIX: changed epic_no to epic
        phone_no = request.form.get("phone", "").strip()        # FIX: changed phone_no to phone
        email = request.form.get("email", "").strip()
        image_data = request.form.get("image_data") 

        if not image_data:
            return render_template("register.html", error="Camera snapshot missing. Please allow camera.")

        # 1. Image Processing
        try:
            base64_str = image_data.split(",")[1]
            img_bytes = base64.b64decode(base64_str)
            temp_img_path = f"temp_reg_{aadhaar}.jpg"
            with open(temp_img_path, "wb") as f:
                f.write(img_bytes)
        except Exception as e:
            return render_template("register.html", error="Image processing failed.")

        # 2. Extract Face Encoding FIRST (Don't check DB before this)
        encoding = extract_face_encoding(temp_img_path)
        if os.path.exists(temp_img_path): os.remove(temp_img_path)

        if encoding is None:
            return render_template("register.html", error="Face not clearly visible. Please try again.")

        # 3. GET TRUTH VALUES (Check both DB and Face)
        with get_db() as conn:
            existing_aadhaar = conn.execute("SELECT * FROM users WHERE aadhaar=?", (aadhaar,)).fetchone()
            existing_epic = conn.execute("SELECT * FROM users WHERE epic_no=?", (epic_no,)).fetchone()
            existing_phone = conn.execute("SELECT * FROM users WHERE phone_no=?", (phone_no,)).fetchone()
        
        face_exists = check_fraud_face(encoding)

        # ==========================================
        # 4. THE MASTER CROSS-REFERENCE LOGIC
        # ==========================================
        if face_exists:
            if not existing_aadhaar and not existing_epic:
                return render_template("register.html", error="This face is already registered with different data.")
            elif existing_aadhaar and not existing_epic:
                return render_template("register.html", error="This user is already registered, but the EPIC does not match the Aadhaar.")
            elif not existing_aadhaar and existing_epic:
                return render_template("register.html", error="This user is already registered, but the Aadhaar does not match the EPIC.")
            else:
                return render_template("register.html", error="You are already completely registered! Please login to vote.")
        else:
            if existing_aadhaar and existing_epic:
                return render_template("register.html", error="This Aadhaar and EPIC are already registered with a different face.")
            elif existing_aadhaar:
                return render_template("register.html", error="This Aadhaar card is registered with another EPIC.")
            elif existing_epic:
                return render_template("register.html", error="This EPIC is already registered with another Aadhaar.")
            elif existing_phone:
                return render_template("register.html", error="This Phone Number is already registered with another user.")

        # ==========================================
        # 5. ALL CLEAR - REGISTER THE USER
        # ==========================================
        encoding_str = json.dumps(encoding.tolist())
        with get_db() as conn:
            conn.execute(
                "INSERT INTO users (aadhaar, epic_no, phone_no, email, face_encoding, created_at) VALUES (?, ?, ?, ?, ?, ?)",
                (aadhaar, epic_no, phone_no, email, encoding_str, datetime.utcnow().isoformat())
            )
        
        return render_template("register.html", success="Registration Successful! Now you can go for vote.")

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        # DEBUG LOGS: Yeh terminal mein print karega ki form se kya aaya hai
        print("====== LOGIN DEBUG ======")
        print("Raw Form Data:", request.form)
        
        # Check dono variables (kya pata form mein epic_no ho ya epic)
        aadhaar = request.form.get("aadhaar", "").strip()
        epic_no = request.form.get("epic", "").strip().upper()
        
        # Agar "epic" se nahi mila, toh "epic_no" try karega (Fail-safe)
        if not epic_no:
            epic_no = request.form.get("epic_no", "").strip().upper()

        print(f"Aadhaar received: '{aadhaar}'")
        print(f"EPIC received: '{epic_no}'")
        print("=========================")

        with get_db() as conn:
            setting = conn.execute("SELECT voting_active FROM settings WHERE id=1").fetchone()
            if setting["voting_active"] == 0:
                return render_template("login.html", error="Voting Session is currently CLOSED by Admin.")

            user = conn.execute("SELECT * FROM users WHERE aadhaar=? AND epic_no=?", (aadhaar, epic_no)).fetchone()
            
            if not user:
                return render_template("login.html", error="User not found. Please Register First.")
            if user["voted"] == 1:
                return render_template("login.html", error="You have already voted in this session.")

            session["voter_id"] = user["id"]
            return redirect(url_for("vote"))
            
    return render_template("login.html")

@app.route("/vote", methods=["GET", "POST"])
def vote():
    if "voter_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        party = request.form.get("party")
        voter_id = session["voter_id"]
        image_data = request.form.get("image_data") 

        if not image_data:
            return render_template("vote.html", parties=PARTIES, error="Camera snapshot missing. Please allow camera.")

        try:
            base64_str = image_data.split(",")[1]
            img_bytes = base64.b64decode(base64_str)
            temp_img_path = f"temp_vote_{voter_id}.jpg"
            with open(temp_img_path, "wb") as f:
                f.write(img_bytes)
        except Exception as e:
            return render_template("vote.html", parties=PARTIES, error="Image processing failed.")

        live_encoding = extract_face_encoding(temp_img_path)
        if os.path.exists(temp_img_path): os.remove(temp_img_path)

        if live_encoding is None:
            return render_template("vote.html", parties=PARTIES, error="Face not clearly visible.")

        with get_db() as conn:
            user = conn.execute("SELECT face_encoding FROM users WHERE id=?", (voter_id,)).fetchone()
            saved_encoding = np.array(json.loads(user["face_encoding"]))
            match = face_recognition.compare_faces([saved_encoding], live_encoding, tolerance=0.5)[0]
            
            if not match:
                return render_template("vote.html", parties=PARTIES, error="Face verification failed! You are not the owner of this Aadhaar.")

            conn.execute("UPDATE users SET voted=1, party=? WHERE id=?", (party, voter_id))
            session.pop("voter_id", None)
            return render_template("index.html", success=f"Aapka vote {party} ko securely cast ho gaya hai!")

    return render_template("vote.html", parties=PARTIES)

@app.route("/admin/reset_session")
def reset_session():
    with get_db() as conn:
        conn.execute("UPDATE users SET voted = 0, party = NULL")
        conn.execute("UPDATE settings SET voting_active = 1 WHERE id = 1")
    return redirect(url_for("admin"))

@app.route("/admin/end_session")
def end_session():
    with get_db() as conn:
        conn.execute("UPDATE settings SET voting_active = 0 WHERE id = 1")
    return redirect(url_for("admin"))

@app.route("/admin")
def admin():
    with get_db() as conn:
        total_voters = conn.execute("SELECT COUNT(*) as count FROM users").fetchone()["count"]
        votes_cast = conn.execute("SELECT COUNT(*) as count FROM users WHERE voted=1").fetchone()["count"]
        party_votes = conn.execute("SELECT party, COUNT(*) as count FROM users WHERE voted=1 GROUP BY party").fetchall()
        setting = conn.execute("SELECT voting_active FROM settings WHERE id=1").fetchone()
        is_active = setting["voting_active"]

    return render_template("admin.html", 
                           total_voters=total_voters, 
                           votes_cast=votes_cast, 
                           party_votes=party_votes, 
                           is_active=is_active)

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)