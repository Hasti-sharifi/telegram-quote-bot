import telebot
import base
import app_api

bot = telebot.TeleBot(base.TOKEN)
print("Bot created...")

@bot.message_handler(commands=['start'])
def get_start(message):
    bot.send_message(message.chat.id, text="Welcome to the quote bot!\n" \
    "Here you can find your quote and random ones.")
    markup = telebot.types.ReplyKeyboardMarkup(row_width=3)
    btn1 = telebot.types.KeyboardButton(text="Random🎲")
    btn2 = telebot.types.KeyboardButton(text="Search🔎")
    btn3 = telebot.types.KeyboardButton(text="Help❓")
    markup.add(btn1, btn2, btn3)

    bot.send_message(message.chat.id, text="Choose one of the option...", reply_markup=markup)

@bot.message_handler(commands=['all_quote'])
def get_all_quote(message):
    result = app_api.get_all_quote()
    bot.send_message(message.chat.id, text="\n\n".join(result))

@bot.message_handler(func=lambda message : True)
def options(message):
    if message.text == "Random🎲":
        msg = bot.send_message(message.chat.id, text="How many random quotes do you want?")
        bot.register_next_step_handler(msg, get_number)

    elif message.text == "Search🔎":
        msg = bot.send_message(message.chat.id, text="Enter your word or atuor name:")
        bot.register_next_step_handler(msg, get_quote)

    elif message.text == "Help❓":
        markup = telebot.types.InlineKeyboardMarkup(row_width=2)

        btn1 = telebot.types.InlineKeyboardButton(text="Email📧", callback_data="email")
        btn2 = telebot.types.InlineKeyboardButton(text="Phone📞", callback_data="phone")
        markup.add(btn1, btn2)

        bot.send_message(
            message.chat.id,
            text="With /start command bot gets started\n\n"
                "Random option you can enter any number you want and get random quotes\n\n"
                "Search option you can enter a word or the author name to find what you are looking for\n\n"
                "With /all_quote you can get all the quotes.\n\n"
                "For more information, contact us:",
            reply_markup=markup)
        
def get_number(message):
    try:
        num = int(message.text)

        result = app_api.random_quote(num)
        bot.send_message(message.chat.id, text="\n\n".join(result))

    except ValueError:
        bot.send_message(message.chat.id, text="Please enter a valid number!")

def get_quote(message):
        word = message.text
        result = app_api.find_by_word(word)
        if isinstance(result, list):
            bot.send_message(message.chat.id, text="\n\n".join(result))
        else:
            bot.send_message(message.chat.id, text="No quote found!")

@bot.callback_query_handler(func=lambda call: True)
def callback_options(call):
    if call.data == "email":
        bot.send_message(
            call.message.chat.id,
            text="H.sharifi8413@gmail.com"
        )

    elif call.data == "phone":
        bot.send_message(
            call.message.chat.id,
            text="0937377373"
        )

    bot.answer_callback_query(call.id)

if __name__ == '__main__':
    bot.infinity_polling()    