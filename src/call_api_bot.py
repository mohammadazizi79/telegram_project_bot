import telebot
import base
import app_api


bot = telebot.TeleBot(base.TOKEN)
print("bot api created....")

@bot.message_handler(commands=["api"])
def call_api(message):
    msg = bot.send_message(message.chat.id, text="Enter movie id(1-250)")
    bot.register_next_step_handler(msg, get_movie_info)

def get_movie_info(message):
    movie_id = int(message.text)
    if movie_id < 0 and movie_id > 250:
        bot.send_message(message.chat.id, text="your id not in list")

    else:
        result = app_api.get_movie_info_by_id(movie_id)

        bot.send_message(message.chat.id, f"{result[0]} - {result[-1]}")

if __name__ == "__main__":
    bot.infinity_polling()