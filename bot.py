import os
import time
import requests

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

SHEET_URL = "https://docs.google.com/spreadsheets/d/1fJD9M_nn77C-oErZLp-xWb257A7pG7aTxf7tOkvx2Ik/edit"

CHECK_INTERVAL = 10


def send_alert():
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    text = (
        "📞🚨 INCOMING ALERT 🚨📞\n\n"
        "📊 Google Sheet أصبح قابل للتعديل!\n\n"
        "🔔 RING RING RING..."
    )

    # نبعت الرسالة 3 مرات عشان تعمل notification مزعج زي المكالمة
    for _ in range(3):
        requests.post(url, data={
            "chat_id": CHAT_ID,
            "text": text
        })


def is_editable():
    try:
        r = requests.get(
            SHEET_URL,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=10
        )
        html = r.text

        return ("role=writer" in html or "anyone_with_link" in html)

    except:
        return False


def main():
    print("Monitoring started...")

    last = False

    while True:
        now = is_editable()

        if now and not last:
            send_alert()

        last = now
        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    main()