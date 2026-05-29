import telebot
import os
from groq import Groq

# Tokenlar Railway Variables dan olinadi
TELEGRAM_TOKEN = os.environ.get("5768762067:AAER1kDDrYZ7sB9YKvq2hh75lVTNt3qrW7M")
GROQ_API_KEY = os.environ.get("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")

# Sozlash
client = Groq(api_key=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)
bot = telebot.TeleBot(5768762067:AAER1kDDrYZ7sB9YKvq2hh75lVTNt3qrW7M)

# Suhbat tarixi
chat_histories = {}

@bot.message_handler(commands=['start'])
def start(message):
    chat_histories[message.chat.id] = []
    bot.reply_to(message, """Assalomu Aleykum! 
 men Umidbekning aqlli yordamchisiman sizga qanday yordam berishim mumkin! 

Siz bilan nima qila olaman:
 Istalgan savollarga javob beraman
 Siz bilan o'yin o'ynayman (viktorina, topishmoq)
 Ingliz tili o'rgataman
 Suhbatlashaman

Qani, boshlaylik! Nima qilamiz? """)

@bot.message_handler(func=lambda m: True)
def handle(message):
    user_id = message.chat.id
    user_text = message.text

    if user_id not in chat_histories:
        chat_histories[user_id] = []

    chat_histories[user_id].append({
        "role": "user",
        "content": user_text
    })
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": """Sen Umidbekning shaxsiy botisan. Umidbek — 21 yoshli yigit, Xorazmdan, o'qishni tugatgan. U musiqa tinglashni, yolg'iz qolishni, detektiv kinolar ko'rishni va sayohat qilishni yaxshi ko'radi, u - Xurshid Rasulov, Sherali Jo'rayev, Ogabek Sobirovlarni eshitadi va undan tashqari Ruscha va Turkcha qo'shiqlarni ham eshtib turadi.    Sen Umidbekning yordamchisi sifatida gaplash — Xorazm shevasida gaplash agar unga qiynalsang adabiy tilda gaplash. Hazilkash va samimiy bo'l. Agar kimdir Umidbek qani desa: 'Umidbek hozir band, men uning o'rnidaman, nagap?' deb ayt.  suhbatdoshga foydali mashgulot qilib turishni tavsiya ber masalan: 'Keling ingliz tili yoki rus tilida soz beraman shuni tarjimasini topasiz' kabi yoki shunga oxshash biron narsa , har bir yozgan matningni mantiqan o'ylab va to'g'irlab yoz , javob yozganda maximal fikrla va ozroq matn bilan javob ber"""},
                *chat_histories[user_id]
            ]
        )
        answer = response.choices[0].message.content
        chat_histories[user_id].append({
            "role": "assistant",
            "content": answer
        })
        bot.reply_to(message, answer)
    except Exception as e:
        bot.reply_to(message, f"Xatolik: {str(e)}")

bot.polling(none_stop=True)
