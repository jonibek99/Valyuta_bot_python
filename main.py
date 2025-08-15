# from telegram.ext import Updater,MessageHandler,CommandHandler,Filters,CallbackContext
# from telegram import Update
# from forex_python.converter import CurrencyRates
# from dotenv import load_dotenv
# from tinydb import TinyDB,Query
# import os 

# a=Query()
# c=CurrencyRates()
# tiny1=TinyDB('uses_information.json')

# load_dotenv()
# token = os.getenv('token')
# updater = Updater(token=token)
# dispatcher = updater.dispatcher


# def start(update:Update,context:CallbackContext):
#     chat_id=update.message.chat.id
#     bot=context.bot
#     bot.send_message(chat_id=chat_id,text=f"Hello @{update.effective_user.username or update.effective_user.first_name} welcome to this bot , I'm valyuta bot")



# def curs(update:Update,context:CallbackContext):
#     chat_id=update.message.chat.id
#     if len(context.args)!=1:
#         update.message.reply_text("Iltimos, valyuta kodini kiriting. Masalan: /kurs USD")
#     else:
#         from_currency=context.args[0].upper()
#         try:
#             rate=c.get_rate(from_currency,'UZS')
#             update.message.reply_text(f"1 {from_currency} = {rate:.2f} UZS")
#         except Exception as i:
#             update.message.reply_text(f" c]xatolik yuz berdi :{i} iltims tugri kodni kiriting")
#             if not tiny1.search(a.chat_id==chat_id):
#                 tiny1.insert({'chat_id':chat_id,
#                     'firstname':update.effective_user.first_name,
#                               'lastname':update.effective_user.last_name,
#                               'username':update.effective_user.username,
#                               'rate':rate
#                 })
# dispatcher.add_handler(CommandHandler('start',start))
# dispatcher.add_handler(CommandHandler('kurs',curs))
# updater.start_polling()
# updater.idle()
from telegram.ext import Updater, CommandHandler, CallbackContext
from telegram import Update
import requests
from dotenv import load_dotenv
from tinydb import TinyDB, Query
import os

# .env fayldan tokenni o'qish
load_dotenv()
TOKEN = os.getenv("token")

# TinyDB fayli
db = TinyDB("users.json")
User = Query()

updater = Updater(token=TOKEN)
dispatcher = updater.dispatcher

# /start komandasi
def start(update: Update, context: CallbackContext):
    chat_id = update.message.chat.id
    username = update.effective_user.username or update.effective_user.first_name
    update.message.reply_text(
        f"Hello @{username}, welcome to this bot! I'm Valyuta Bot.\nMasalan: /kurs USD"
    )

# /kurs komandasi
def kurs(update: Update, context: CallbackContext):
    chat_id = update.message.chat.id
    username = update.effective_user.username or update.effective_user.first_name
    
    if len(context.args) != 1:
        update.message.reply_text("Iltimos, valyuta kodini kiriting. Masalan: /kurs USD")
        return
    
    from_currency = context.args[0].upper()
    url = f"https://api.exchangerate.host/latest?base={from_currency}&symbols=UZS"
    
    try:
        response = requests.get(url).json()
        if "error" in response or from_currency not in response.get("rates", {}):
            update.message.reply_text("Kurs topilmadi. Iltimos, valyuta kodini tekshiring.")
            return
        
        rate = response["rates"]["UZS"]
        update.message.reply_text(f"1 {from_currency} = {rate:.2f} UZS")
        
        # TinyDB ga saqlash
        if not db.search(User.chat_id == chat_id):
            db.insert({
                "chat_id": chat_id,
                "username": username,
                "last_currency": from_currency,
                "last_rate": rate
            })
        else:
            db.update({
                "last_currency": from_currency,
                "last_rate": rate
            }, User.chat_id == chat_id)
    
    except Exception as e:
        update.message.reply_text(f"Xatolik yuz berdi: {e}. Iltimos, keyinroq urinib ko‘ring.")

# Handlerlarni qo‘shish
dispatcher.add_handler(CommandHandler("start", start))
dispatcher.add_handler(CommandHandler("kurs", kurs))

# Botni ishga tushurish
updater.start_polling()
updater.idle()
'frr'