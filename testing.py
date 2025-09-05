import os
import sqlite3
from flask import Flask, request, render_template_string, redirect
import subprocess
import re

app = Flask(__name__)

# Vulnerable Code Example 1: SQL Injection
def get_user_details(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE id = {user_id}"  # Vulnerable to SQL Injection
    cursor.execute(query)
    return cursor.fetchall()

# Vulnerable Code Example 2: Command Injection
def run_shell_command(command):
    result = subprocess.run(command, shell=True, capture_output=True, text=True)  # Vulnerable to Command Injection
    return result.stdout

# Vulnerable Code Example 3: Cross-Site Scripting (XSS)
@app.route("/user/<username>")
def user_profile(username):
    # Vulnerable to XSS because it directly inserts user input into the HTML
    return render_template_string(f'<h1>Welcome {username}!</h1>')

# Vulnerable Code Example 4: Insecure File Upload
@app.route("/upload", methods=["POST"])
def upload_file():
    file = request.files["file"]
    filename = file.filename
    file.save(os.path.join("uploads", filename))  # Vulnerable to path traversal and malicious file uploads

    return "File uploaded successfully!"

# Vulnerable Code Example 5: Insecure Deserialization
import pickle

def load_user_data(pickle_data):
    # Vulnerable to deserialization attack
    return pickle.loads(pickle_data)

@app.route("/vulnerabilities", methods=["GET", "POST"])
def check_vulnerabilities():
    if request.method == "POST":
        user_id = request.form["user_id"]
        details = get_user_details(user_id)  # SQL Injection vulnerability
        return render_template_string(f"User details: {details}")

    return '''
        <form method="POST">
            User ID: <input type="text" name="user_id">
            <input type="submit" value="Check">
        </form>
    '''

if __name__ == "__main__":
    app.run(debug=True)
