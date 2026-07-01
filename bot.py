import telebot
from telebot import types

# ضع توكن البوت الخاص بك هنا
BOT_TOKEN = "8526111413:AAE1RvFvuUnPqF_NeO2lbEXW7BZvKu5uyeQ"
# يوزر قناتك بدون @
CHANNEL_USERNAME = "A_T7_R"

bot = telebot.TeleBot(BOT_TOKEN)

# دالة للتحقق من الاشتراك الإجباري
def check_sub(user_id):
    try:
        member = bot.get_chat_member(f"@{CHANNEL_USERNAME}", user_id)
        if member.status in ['creator', 'administrator', 'member']:
            return True
        return False
    except Exception:
        # في حال حدوث خطأ (مثلاً البوت ليس مشرفاً في القناة بعد)
        return False

# أمر البدء /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_id = message.from_user.id
    
    # التحقق من الاشتراك
    if not check_sub(user_id):
        markup = types.InlineKeyboardMarkup()
        btn_sub = types.InlineKeyboardButton("اضغط هنا للاشتراك في القناة 📢", url=f"https://t.me{CHANNEL_USERNAME}")
        btn_check = types.InlineKeyboardButton("تحقق من الاشتراك ✅", callback_data="check_again")
        markup.add(btn_sub)
        markup.add(btn_check)
        
        bot.send_message(message.chat.id, "⚠️ عذراً عزيزي، يجب عليك الاشتراك في القناة أولاً لتتمكن من استخدام صانع البوتات المتطور!", reply_markup=markup)
        return

    # القائمة الرئيسية إذا كان مشتركاً
    main_menu(message.chat.id)

def main_menu(chat_id):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_create = types.KeyboardButton("🛠️ صنع بوت جديد")
    btn_my_bots = types.KeyboardButton("🤖 بوتاتي المصنوعة")
    markup.add(btn_create, btn_my_bots)
    
    bot.send_message(chat_id, "👋 مرحباً بك في صانع البوتات المتطور!\n\nيمكنك الآن البدء بصنع بوتك الخاص بك مجاناً عبر الخيارات أدناه.", reply_markup=markup)

# التعامل مع ضغط أزرار التحقق
@bot.callback_query_handler(func=lambda call: call.data == "check_again")
def check_callback(call):
    if check_sub(call.from_user.id):
        bot.answer_callback_query(call.id, "شكراً لك! تم تفعيل البوت بنجاح ✨")
        main_menu(call.message.chat.id)
    else:
        bot.answer_callback_query(call.id, "❌ لم تشترك في القناة بعد! رجاءً اشترك أولاً.", show_alert=True)

# استقبال النصوص والأزرار العادية
@bot.message_handler(func=lambda message: True)
def handle_messages(message):
    user_id = message.from_user.id
    
    # فحص الاشتراك الإجباري مع كل رسالة لحماية البوت
    if not check_sub(user_id):
        send_welcome(message)
        return

    if message.text == "🛠️ صنع بوت جديد":
        bot.send_message(message.chat.id, "🤖 قريباً سيتم فتح قسم المطورين وإضافة أنواع البوتات (حماية، تواصل، زغرفة، ألعاب...) لتصنعها بضغطة زر!")
    elif message.text == "🤖 بوتاتي المصنوعة":
        bot.send_message(message.chat.id, "📭 ليس لديك أي بوتات مصنوعة حالياً.")

# تشغيل البوت باستمرار
print("🤖 البوت يعمل الآن بنجاح...")
bot.infinity_polling()
