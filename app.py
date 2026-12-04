import requests, time, os, threading
from flask import Flask

TOKEN = os.environ.get("TOKEN", "")
CHAT_ID = None

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot khdam!"

def get_chat_id():
    global CHAT_ID
    try:
        r = requests.get(f"https://api.telegram.org/bot{TOKEN}/getUpdates", timeout=10).json()
        for u in r.get("result", []):
            if "message" in u:
                CHAT_ID = u["message"]["chat"]["id"]
                return CHAT_ID
    except Exception as e:
        print(e)
    return None

def send(msg):
    if CHAT_ID:
        try:
            requests.get(f"https://api.telegram.org/bot{TOKEN}/sendMessage", params={"chat_id": CHAT_ID, "text": msg}, timeout=10)
        except: pass

def check():
    urls = ["https://morocco.blsspainvisa.com/", "https://morocco.blsspainvisa.com/book-appointment"]
    for url in urls:
        try:
            r = requests.get(url, timeout=15, headers={"User-Agent": "Mozilla/5.0"})
            text = r.text.lower()
            if "no appointment" not in text and "appointment" in text:
                return True, url
        except: pass
    return False, None

def run_bot():
    get_chat_id()
    print("CHAT_ID =", CHAT_ID)
    if CHAT_ID:
        send("✅ البوت خدام دابا - كيحضي كازا + الرباط + طنجة (سياحة + دراسة)")
    while True:
        found, url = check()
        if found:
            send(f"🚨 تحل رونديفو! دخول دابا: {url}")
            time.sleep(60)
        time.sleep(30)

threading.Thread(target=run_bot, daemon=True).start()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
