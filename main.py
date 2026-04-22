from flask import Flask, render_template, request, flash, redirect, url_for
import json
from datetime import datetime
import smtplib
from email.message import EmailMessage
import os

app = Flask(__name__)
app.secret_key = "super-cute-secret-key"

def save_submission(data):
    # Create submissions directory if it doesn't exist
    if not os.path.exists('submissions'):
        os.makedirs('submissions')
        
    summary_text = (
        f"Date Rating Summary\n"
        f"===================\n"
        f"Timestamp: {data['timestamp']}\n"
        f"Rating: {data['rating']}/10\n"
        f"Feedback: {data['feedback']}\n"
    )
    
    # Create a unique filename based on the timestamp
    filename = f"submissions/rating_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(summary_text)
            f.write("\n\nJSON Data:\n")
            f.write(json.dumps(data, indent=4))
        return True
    except Exception as e:
        print(f"Error saving file: {e}")
        return False

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        rating = request.form.get("rating")
        feedback = request.form.get("feedback")
        
        data = {
            "timestamp": datetime.now().isoformat(),
            "rating": int(rating),
            "feedback": feedback
        }
        
        success = save_submission(data)
        
        if success:
            flash("Thank You Miss Non chalant for your chalancy.")
        else:
            flash("oh no mujh jaise bhadwe ne kuch bug fix nahi kia.")
            
        return redirect(url_for("index"))
        
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)