import os
import requests
from telegram.ext import Application, MessageHandler, filters

BOT_TOKEN = os.getenv("BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def ask_gemini(prompt):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={GEMINI_API_KEY}"

    data = {
        "contents": [
            {
                "parts": [
                    {"text": f"Reply in Hindi/Hinglish naturally: {prompt}"}
                ]
            }
        ]
    }

    response = requests.post(url, json=data)
    result = response.json()

    try:
        return result["candidates"][0]["content"]["parts"][0]["text"]
    except:
        return "Reply generate nahi ho paaya 😅"

async def reply(update, context):
    user_text = update.message.text

    if user_text.lower() == "/start":
        await update.message.reply_text(
            "Namaste 👋\nMain Hindi AI Bot hoon.\nMujhse kuch bhi pooch sakte ho."
        )
        return

    ai_reply = ask_gemini(user_text)
    await update.message.reply_text(ai_reply)

app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT, reply))

print("Hindi AI Bot Running...")
app.run_polling()