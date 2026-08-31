import telebot
import base
import app_api

bot = telebot.TeleBot(base.TOKEN)

print("Bot created...")

# ---------------- START ----------------------
@bot.message_handler(commands=["start"])
def send_message(message):
    # print(message)
    bot.send_message(message.chat.id, text="Welcome to my project bot")

# ----------------- HELP -----------------------
@bot.message_handler(commands=["help", "support"])
def reply_message(message):
    bot.reply_to(message, text="cell_number is NONE😉")

# ------------------ NEWS -----------------------
@bot.message_handler(commands=["news"])
def show_news(message):
    markup = telebot.types.InlineKeyboardMarkup(row_width=1)
    btn1 = telebot.types.InlineKeyboardButton(text="⚽ sport news", url="https://varzesh3.com")
    btn2 = telebot.types.InlineKeyboardButton(text="📢 public news", url="https://entekhab.ir")
    btn3 = telebot.types.InlineKeyboardButton(text="🚗 car news", url="https://bmw.com")
    markup.add(btn1, btn2, btn3)
    bot.send_message(message.chat.id, text="choose your option", reply_markup=markup)

# ------------------- MENU ----------------------
@bot.message_handler(commands=["menu"])
def show_menu(message):
    markup = telebot.types.ReplyKeyboardMarkup()
    btn1 = telebot.types.KeyboardButton(text="🌐 About us")
    btn2 = telebot.types.KeyboardButton(text="📞 Call us")
    btn3 = telebot.types.KeyboardButton(text="🔙 Return")
    markup.add(btn1, btn2, btn3)
    bot.send_message(message.chat.id, text="choose your option", reply_markup=markup)

# ------------------- MOVIE ----------------------
@bot.message_handler(commands=["movie"])
def show_msg(message):
    msg = bot.send_message(message.chat.id, "Enter movie name:")
    bot.register_next_step_handler(msg, show_movie_info)

def show_movie_info(message):
    movie_name = message.text

    result = app_api.get_movie_info_by_name(movie_name)
    info = f'title: {result[0]} / year: {result[2]}'
    bot.send_message(message.chat.id, info)

# -------------------- MUSIC ----------------------
@bot.message_handler(commands=["music"])
def show_music(message):
    msg = bot.send_message(message.chat.id, "Enter music name:")
    bot.register_next_step_handler(msg, show_music_info)

def show_music_info(message):
    music_name = message.text

    result = app_api.get_music_info_by_name(music_name)

    info = f'''
🎵 Track: {result[0]}
💿 Album: {result[1]}
👤 Artist: {result[2]}
🎸 Genre: {result[3]}
'''
    preview_url = result[4]

    bot.send_message(message.chat.id, info)
    bot.send_message(message.chat.id, preview_url)


@bot.message_handler(func=lambda message: True)
def answer_to_other_msg(message):
    if message.text == "🌐 About us":
        description = "project bot"
        bot.send_message(message.chat.id, text=description)

    elif message.text == "📞 Call us":
        email = "support@gmail.com"
        mobile = "09009350011"
        office_add = "Ahwaz"
        info = f'''contact:
        📧 email: {email}
        📱 mobile: {mobile}
        📍 office_add: {office_add}'''
        bot.reply_to(message, text=info)

    elif message.text == "🔙 Return":
        markup = telebot.types.ReplyKeyboardRemove()
        bot.send_message(message.chat.id, text="Return to menu", reply_markup=markup)

    else:
        bot.send_message(message.chat.id, text="Not found")



if __name__ == "__main__":
    bot.infinity_polling()