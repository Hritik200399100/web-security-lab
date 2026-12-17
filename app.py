from flask import Flask, request, render_template, redirect, url_for, session, abort
import sqlite3, os
from pathlib import Path
BASE=Path(__file__).resolve().parent
DB=BASE/"lab.db"
app=Flask(__name__)
app.secret_key=os.environ.get("LAB_SECRET","local-training-only-change-me")
app.config.update(SESSION_COOKIE_HTTPONLY=False, SESSION_COOKIE_SAMESITE="Lax")

def db():
    c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c

def init_db():
    with db() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,username TEXT,password TEXT,role TEXT);
        CREATE TABLE IF NOT EXISTS notes(id INTEGER PRIMARY KEY,owner_id INTEGER,body TEXT);
        DELETE FROM users; DELETE FROM notes;
        INSERT INTO users VALUES(1,'alice','alice123','user'),(2,'bob','bob123','user'),(3,'admin','admin123','admin');
        INSERT INTO notes VALUES(1,1,'Alice private training note'),(2,2,'Bob private training note'),(3,3,'Admin training note');
        """)

@app.before_request
def localhost_only():
    if request.remote_addr not in ("127.0.0.1","::1"):
        abort(403,"This lab is restricted to localhost.")

@app.route("/")
def index(): return render_template("index.html",user=session.get("username"))

@app.route("/login",methods=["GET","POST"])
def login():
    error=""
    if request.method=="POST":
        u=request.form.get("username",""); p=request.form.get("password","")
        # INTENTIONALLY VULNERABLE: SQL injection and plaintext demo passwords.
        q=f"SELECT * FROM users WHERE username='{u}' AND password='{p}'"
        with db() as c: row=c.execute(q).fetchone()
        if row:
            session.update(user_id=row["id"],username=row["username"],role=row["role"])
            return redirect(url_for("dashboard"))
        error="Login failed."
    return render_template("login.html",error=error)

@app.route("/dashboard")
def dashboard():
    if not session.get("user_id"): return redirect(url_for("login"))
    return render_template("dashboard.html",user=session["username"],role=session["role"])

@app.route("/notes/<int:nid>")
def notes(nid):
    if not session.get("user_id"): return redirect(url_for("login"))
    # INTENTIONALLY VULNERABLE: missing owner authorization check (IDOR).
    with db() as c: note=c.execute("SELECT * FROM notes WHERE id=?",(nid,)).fetchone()
    if not note: abort(404)
    return render_template("note.html",note=note)

@app.route("/search")
def search():
    # INTENTIONALLY VULNERABLE: template marks reflected input as safe.
    return render_template("search.html",term=request.args.get("q",""))

@app.route("/profile",methods=["GET","POST"])
def profile():
    if not session.get("user_id"): return redirect(url_for("login"))
    message=request.form.get("display_name","") if request.method=="POST" else ""
    # INTENTIONALLY VULNERABLE: no CSRF token.
    return render_template("profile.html",message=message)

@app.route("/secure-demo/<int:nid>")
def secure_demo(nid):
    if not session.get("user_id"): return redirect(url_for("login"))
    with db() as c:
        note=c.execute("SELECT * FROM notes WHERE id=? AND owner_id=?",(nid,session["user_id"])).fetchone()
    if not note: abort(404)
    return render_template("secure_note.html",note=note)

@app.route("/logout")
def logout(): session.clear(); return redirect(url_for("index"))

if __name__=="__main__":
    init_db()
    print("Local lab: http://127.0.0.1:5000")
    app.run(host="127.0.0.1",port=5000,debug=False)
