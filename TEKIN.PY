from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from pyrogram.errors import UserNotParticipant

# --- SOZLAMALAR ---
API_ID = 1234567 
API_HASH = "your_api_hash"
BOT_TOKEN = "your_bot_token"
CHANNEL = "@TEKIN_AKKAUNT_TARQATAMIZ"

app = Client("pubg_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

FILES = {
    "cat_lednik4": "lednik4.txt",
    "cat_faravon5": "faravon5.txt",
    "cat_koll65": "koll65.txt",
    "cat_voron4": "voron4.txt",
    "cat_lednik7": "lednik7.txt"
}

def check_subscription(user_id):
    try:
        app.get_chat_member(CHANNEL, user_id)
        return True
    except UserNotParticipant:
        return False

@app.on_message(filters.command("start"))
def start(client, message):
    if not check_subscription(message.from_user.id):
        btn = InlineKeyboardMarkup([[InlineKeyboardButton("Kanalga obuna bo'lish", url=f"https://t.me/{CHANNEL.replace('@', '')}")]])
        message.reply("Botdan foydalanish uchun kanalimizga obuna bo'ling!", reply_markup=btn)
        return
    
    message.reply("Botga xush kelibsiz! Telefon raqamingizni kiriting (masalan: +998991234567):")

@app.on_message(filters.text & ~filters.command("start"))
def handle_phone(client, message):
    # Kanal obunasini qayta tekshirish
    if not check_subscription(message.from_user.id):
        message.reply("Avval kanalga obuna bo'ling!")
        return

    buttons = InlineKeyboardMarkup([
        [InlineKeyboardButton("LEDNIK 4", callback_data="cat_lednik4")],
        [InlineKeyboardButton("FARAVON 5", callback_data="cat_faravon5")],
        [InlineKeyboardButton("KOLLEKSIYA 65", callback_data="cat_koll65")],
        [InlineKeyboardButton("VORON 4", callback_data="cat_voron4")],
        [InlineKeyboardButton("LEDNIK 7", callback_data="cat_lednik7")]
    ])
    message.reply("✅ Ro'yxatdan o'tdingiz! Kerakli menyuni tanlang:", reply_markup=buttons)

@app.on_callback_query(filters.regex("^cat_"))
def send_account(client, callback_query):
    # Kanal obunasini qayta tekshirish
    if not check_subscription(callback_query.from_user.id):
        callback_query.answer("⚠️ Avval kanalga obuna bo'ling!", show_alert=True)
        return

    filename = FILES.get(callback_query.data)
    try:
        with open(filename, "r", encoding="utf-8") as f:
            lines = f.readlines()
        
        if not lines:
            callback_query.answer("⚠️ Akkauntlar tugadi!", show_alert=True)
            return

        account = lines[0].strip()
        with open(filename, "w", encoding="utf-8") as f:
            f.writelines(lines[1:])
            
        callback_query.message.edit_text(f"✅ **Akkaunt topildi:**\n\n`{account}`")
    except:
        callback_query.answer("Fayl topilmadi!", show_alert=True)

app.run()