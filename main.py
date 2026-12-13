import asyncio
import logging
import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
TOKEN = "9252172736:AAGoYKB3BLCc1vDwluQPTb83JiYwDIg2d78"
NL = chr(10)
def keep_alive():
    port = int(os.environ.get("PORT", 10000))
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Bot ishlayapti")
        def log_message(self, *a):
            pass
    threading.Thread(target=HTTPServer(("0.0.0.0", port), H).serve_forever, daemon=True).start()
keep_alive()
bot = Bot(token=TOKEN)
dp = Dispatcher()
class Buyurtma(StatesGroup):
    til = State()
    ism = State()
    telefon = State()
    manzil = State()
    tur = State()
    izoh = State()
TEXT = {
    "uz": {
        "salom": "Assalomu alaykum!" + NL + "Premium Renov - Premium darajadagi tamirlash xizmatlari." + NL + "Quyidagilardan birini tanlang:",
        "buyurtma": "Buyurtma berish",
        "narx": "Narxlar",
        "aloqa": "Aloqa",
        "haqida": "Biz haqimizda",
        "ism_sora": "Ismingizni yozing:",
        "tel_sora": "Telefon raqamingizni yuboring:",
        "tel_btn": "Raqamni yuborish",
        "manzil_sora": "Manzilingizni yozing (shahar, tuman, kocha):",
        "tur_sora": "Qaysi turdagi tamirlash kerak?",
        "kv": "Kvartira",
        "uy": "Uy",
        "ofis": "Ofis",
        "orqaga": "Orqaga",
        "izoh_sora": "Qoshimcha izohingiz bolsa yozing (bolmasa - yozing):",
        "qabul": "Buyurtmangiz qabul qilindi!" + NL + "Tez orada ustalarimiz siz bilan boglanadi. Rahmat!",
        "narx_txt": "Narxlar:" + NL + "Kvartira tamiri - 1 m2 dan boshlab" + NL + "Uy tamiri - kelishilgan narxda" + NL + "Ofis tamiri - kelishilgan narxda" + NL + "Aniq narxni bilish uchun buyurtma bering - ustamiz bepul olchovga keladi!",
        "aloqa_txt": "Biz bilan boglanish: Telefon +998 XX XXX XX XX",
        "haqida_txt": "Premium Renov" + NL + "Biz - premium darajadagi tamirlash jamoasi." + NL + "Sifatli materiallar, tajribali ustalar, kafolatli ish.",
        "menu": "Bosh menu:"
    },
    "ru": {
        "salom": "Здравствуйте!" + NL + "Premium Renov - ремонт премиум-класса." + NL + "Выберите один из вариантов:",
        "buyurtma": "Оформить заказ",
        "narx": "Цены",
        "aloqa": "Контакты",
        "haqida": "О нас",
        "ism_sora": "Напишите ваше имя:",
        "tel_sora": "Отправьте ваш номер телефона:",
        "tel_btn": "Отправить номер",
        "manzil_sora": "Напишите ваш адрес (город, район, улица):",
        "tur_sora": "Какой тип ремонта нужен?",
        "kv": "Квартира",
        "uy": "Дом",
        "ofis": "Офис",
        "orqaga": "Назад",
        "izoh_sora": "Напишите дополнительный комментарий (если нет - напишите -):",
        "qabul": "Ваш заказ принят!" + NL + "Вскоре наши мастера свяжутся с вами. Спасибо!",
        "narx_txt": "Цены:" + NL + "Ремонт квартиры - от 1 м2" + NL + "Ремонт дома - договорная цена" + NL + "Ремонт офиса - договорная цена" + NL + "Для точной цены оформите заказ - наш мастер приедет на бесплатный замер!",
        "aloqa_txt": "Связаться с нами: Телефон +998 XX XXX XX XX",
        "haqida_txt": "Premium Renov" + NL + "Мы - команда ремонта премиум-класса." + NL + "Качественные материалы, опытные мастера, работа с гарантией.",
        "menu": "Главное меню:"
    },
    "kz": {
        "salom": "Сәлеметсіз бе!" + NL + "Premium Renov - премиум деңгейдегі жөндеу қызметтері." + NL + "Төмендегілердің бірін таңдаңыз:",
        "buyurtma": "Тапсырыс беру",
        "narx": "Бағалар",
        "aloqa": "Байланыс",
        "haqida": "Біз туралы",
        "ism_sora": "Атыңызды жазыңыз:",
        "tel_sora": "Телефон нөміріңізді жіберіңіз:",
        "tel_btn": "Нөмірді жіберу",
        "manzil_sora": "Мекенжайыңызды жазыңыз (қала, аудан, көше):",
        "tur_sora": "Қандай жөндеу керек?",
        "kv": "Пәтер",
        "uy": "Үй",
        "ofis": "Кеңсе",
        "orqaga": "Артқа",
        "izoh_sora": "Қосымша пікіріңіз болса жазыңыз (болмаса - жазыңыз):",
        "qabul": "Тапсырысыңыз қабылданды!" + NL + "Жақын арада шеберлеріміз сізбен байланысады. Рахмет!",
        "narx_txt": "Бағалар:" + NL + "Пәтер жөндеу - 1 м2 ден бастап" + NL + "Үй жөндеу - келісілген баға" + NL + "Кеңсе жөндеу - келісілген баға" + NL + "Нақты бағаны білу үшін тапсырыс беріңіз - шеберіміз тегін өлшеуге келеді!",
        "aloqa_txt": "Бізбен байланыс: Телефон +998 XX XXX XX XX",
        "haqida_txt": "Premium Renov" + NL + "Біз - премиум деңгейдегі жөндеу тобы." + NL + "Сапалы материалдар, тәжірибелі шеберлер, кепілдікпен жұмыс.",
        "menu": "Басты мәзір:"
    }
}
def menu_yasa(til):
    t = TEXT[til]
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text=t["buyurtma"])], [KeyboardButton(text=t["narx"]), KeyboardButton(text=t["aloqa"])], [KeyboardButton(text=t["haqida"])]], resize_keyboard=True)
def tur_yasa(til):
    t = TEXT[til]
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text=t["kv"])], [KeyboardButton(text=t["uy"])], [KeyboardButton(text=t["ofis"])], [KeyboardButton(text=t["orqaga"])]], resize_keyboard=True)
til_menu = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="Uzbekcha")], [KeyboardButton(text="Русский")], [KeyboardButton(text="Қазақша")]], resize_keyboard=True)
@dp.message(CommandStart())
async def start(message: types.Message, state: FSMContext):
    await state.clear()
    await state.set_state(Buyurtma.til)
    await message.answer("Tilni tanlang / Выберите язык / Тілді таңдаңыз:", reply_markup=til_menu)
@dp.message(Buyurtma.til)
async def til_tanla(message: types.Message, state: FSMContext):
    if message.text == "Uzbekcha":
        til = "uz"
    elif message.text == "Русский":
        til = "ru"
    elif message.text == "Қазақша":
        til = "kz"
    else:
        await message.answer("Tilni tan
