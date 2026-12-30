import os
import requests

def send_telegram_message(message):
    # گرفتن اطلاعات از متغیرهای محیطی گیت‌هاب (برای امنیت)
    token = os.environ.get("TELEGRAM_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")
    
    if not token or not chat_id:
        print("❌ خطا: توکن یا چت‌آیدی تلگرام تنظیم نشده است!")
        return

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "Markdown"
    }
    
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            print("✅ پیام با موفقیت به تلگرام حمید ارسال شد!")
        else:
            print(f"❌ خطا از طرف تلگرام: {response.text}")
    except Exception as e:
        print(f"⚠️ خطای ارتباطی: {e}")

if __name__ == "__main__":
    print("🚀 ربات تحلیلگر حمید روشن شد...")
    send_telegram_message("🤖 **سلام حمید جان!**\n\nربات تحلیلگر بازار روی گیت‌هاب با موفقیت مستقر شد و پاش رو گذاشت رو گاز! 🚀🔥")
  
