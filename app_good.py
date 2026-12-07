from flask import Flask, request, jsonify, session, redirect
import re
app = Flask(__name__)
app.secret_key = "mazeka123"
PASSWORD = "2005"

@app.route("/", methods=["GET","POST"])
def index():
    if not session.get("ok"):
        if request.method=="POST" and request.form.get("password")==PASSWORD:
            session["ok"]=True
            return redirect("/")
        return open("templates/login.html").read()
    return open("templates/index.html").read()

@app.route("/api/phone/<num>")
def api_phone(num):
    clean = re.sub(r'\D','',num)
    if clean.startswith("20"): clean="0"+clean[2:]
    carrier="UNKNOWN"
    if clean.startswith("010"): carrier="VODAFONE - EGYPT"
    elif clean.startswith("011"): carrier="ETISALAT - EGYPT"
    elif clean.startswith("012"): carrier="ORANGE - EGYPT"
    elif clean.startswith("015"): carrier="WE - EGYPT"
    intl="20"+clean[1:] if clean.startswith("0") else clean
    profiles=[
        {"name":"WhatsApp - My Profile","url":f"https://wa.me/{intl}"},
        {"name":"Telegram - My Profile","url":f"https://t.me/+{intl}"},
        {"name":"Truecaller - My Name","url":f"https://www.truecaller.com/search/eg/{clean}"},
        {"name":"Sync.me - My Name","url":f"https://sync.me/search/?q={clean}"},
        {"name":"GetContact - My Name","url":f"https://getcontact.com/search/{clean}"},
    ]
    posts=[
        {"name":"Facebook - Posts with my number","url":f"https://www.facebook.com/search/top?q={clean}"},
        {"name":"Google - Posts with my number","url":f"https://www.google.com/search?q=%22{clean}%22"},
        {"name":"Instagram - Posts with my number","url":f"https://www.google.com/search?q=site:instagram.com+%22{clean}%22"},
        {"name":"X - Posts with my number","url":f"https://x.com/search?q={clean}"},
    ]
    return jsonify({"number":num,"carrier":carrier,"country":"EGYPT +20","holehe_note":"Phone - Perfect, dont touch","profiles":profiles,"posts":posts,"delete_links":{"facebook":"https://www.facebook.com/help/224562897555674","google":"https://myaccount.google.com/third-party-access"}})

@app.route("/api/email/<email>")
def api_email(email):
    user = email.split("@")[0] if "@" in email else email
    user_clean = re.sub(r'[^a-zA-Z0-9_.-]', '', user)
    domain = email.split("@")[1] if "@" in email else ""
    profiles=[
        {"name":f"TikTok - @{user_clean}","url":f"https://www.tiktok.com/@{user_clean}"},
        {"name":f"Instagram - @{user_clean}","url":f"https://www.instagram.com/{user_clean}/"},
        {"name":f"YouTube - @{user_clean}","url":f"https://www.youtube.com/@{user_clean}"},
        {"name":f"X - @{user_clean}","url":f"https://x.com/{user_clean}"},
        {"name":f"Pinterest - @{user_clean}","url":f"https://www.pinterest.com/{user_clean}/"},
        {"name":f"Reddit - @{user_clean}","url":f"https://www.reddit.com/user/{user_clean}/"},
        {"name":f"Snapchat - @{user_clean}","url":f"https://www.snapchat.com/add/{user_clean}"},
        {"name":f"TradingView - @{user_clean}","url":f"https://www.tradingview.com/u/{user_clean}/"},
        {"name":f"Spotify - @{user_clean}","url":f"https://open.spotify.com/user/{user_clean}"},
    ]
    posts=[
        {"name":"Google - Search Gmail","url":f"https://www.google.com/search?q=%22{email}%22"},
        {"name":"Google - Search Username","url":f"https://www.google.com/search?q=%22{user_clean}%22"},
    ]
    # ===== الجديد هنا: فحص التسريب =====
    breach=[
        {"name":"1 - HaveIBeenPwned - هل الجيميل اتسرب؟ (الاهم)","url":f"https://haveibeenpwned.com/account/{email}"},
        {"name":"2 - Epieos - هل الجيميل مربوط بجوجل؟","url":f"https://epieos.com/?q={email}"},
        {"name":"3 - Firefox Monitor - فحص التسريب من موزيلا","url":f"https://monitor.mozilla.org/user/breaches?email={email}"},
        {"name":"4 - Google - دور على الجيميل ده في التسريبات","url":f"https://www.google.com/search?q=%22{email}%22+leak+breach"},
        {"name":"5 - Google - دور على اليوزر في التسريبات","url":f"https://www.google.com/search?q=%22{user_clean}%22+password+leak"},
    ]
    return jsonify({"email":email,"username_from_email":user_clean,"domain":domain,"country":"EGYPT - GOOGLE ACCOUNT","holehe_note":"Gmail - Username + Breach Check","profiles":profiles,"posts":posts,"breach_check":breach,"epieos_link":f"https://epieos.com/?q={email}","delete_links":{"google_sites":"https://myaccount.google.com/third-party-access","google_account":"https://myaccount.google.com/delete-services-or-your-account","facebook":"https://www.facebook.com/settings","haveibeenpwned":f"https://haveibeenpwned.com/account/{email}"}})
@app.route("/logout")
def logout():
    session.clear(); return redirect("/")
if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
