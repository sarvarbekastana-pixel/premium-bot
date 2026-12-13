import asyncio
import logging
import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove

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
        "salom": "Zdravstvuyte!" + NL + "Premium Renov - remont premium-klassa." + NL + "Vyberite odin iz variantov:",
        "buyurtma": "Oformit zakaz",
        "narx": "Tseny",
        "aloqa": "Kontakty",
        "haqida": "O nas",
        "ism_sora": "Napishite vashe imya:",
        "tel_sora": "Otpravte vash nomer telefona:",
        "tel_btn": "Otpravit nomer",
        "manzil_sora": "Napishite vash adres (gorod, rayon, ulitsa):",
        "tur_sora": "Kakoy tip remonta nujen?",
        "kv": "Kvartira",
        "uy": "Dom",
        "ofis": "Ofis",
        "orqaga": "Nazad",
        "izoh_sora": "Napishite dopolnitelnyy kommentariy (esli net - napishite -):",
        "qabul": "Vash zakaz prinyat!" + NL + "Vskore nashi mastera svyajutsya s vami. Spasibo!",
        "narx_txt": "Tseny:" + NL + "Remont kvartiry - ot 1 m2" + NL + "Remont doma - dogovornaya tsena" + NL + "Remont ofisa - dogovornaya tsena",
        "aloqa_txt": "Svyazatsya s nami: Telefon +998 XX XXX XX XX",
        "haqida_txt": "Premium Renov" + NL + "My - komanda remonta premium-klassa." + NL + "Kachestvennye materialy, opytnye mastera, rabota s garantiey.",
        "menu": "Glavnoe menyu:"
    },
    "kz": {
        "salom": "Salemetsiz be!" + NL + "Premium Renov - premium dengaydegi jondeu qyzmetteri." + NL + "Tomendegilerdin birin tandanyz:",
        "buyurtma": "Tapsyrys beru",
        "narx": "Bagalar",
        "aloqa": "Baylanys",
        "haqida": "Biz turaly",
        "ism_sora": "Atynyzdy jazygyz:",
        "tel_sora": "Telefon nomirinizdi jiberiniz:",
        "tel_btn": "Nomirdi jiberu",
        "manzil_sora": "Mekenjayynyzdy jazygyz (qala, audan, koshe):",
        "tur_sora": "Qanday jondeu kerek?",
        "kv": "Pater",
        "uy": "Uy",
        "ofis": "Kense",
        "orqaga": "Artqa",
        "izoh_sora": "Qosymsha pikiriniz bolsa jazygyz (bolmasa - jazygyz):",
        "qabul": "Tapsyrysynyz qabyldandy!" + NL + "Jaqyn arada sheberlerimiz sizben baylanysady. Rahmet!",
        "narx_txt": "Bagalar:" + NL + "Pater jondeu - 1 m2 den bastap" + NL + "Uy jondeu - kelisilgen baga" + NL + "Kense jondeu - kelisilgen baga",
        "aloqa_txt": "Bizben baylanys: Telefon +998 XX XXX XX XX",
        "haqida_txt": "Premium Renov" + NL + "Biz - premium dengaydegi jondeu toby." + NL + "Sapaly materialdar, tajiribeli sheberler, kepildikpen jumys.",
        "menu": "Basty mazir:"
    }
}

def menu_yasa(til):
    t = TEXT[til]
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text=t["buyurtma"])], [KeyboardButton(text=t["narx"]), KeyboardButton(text=t["aloqa"])], [KeyboardButton(text=t["haqida"])]], resize_keyboard=True)

def tur_yasa(til):
    t = TEXT[til]
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text=t["kv"])], [KeyboardButton(text=t["uy"])], [KeyboardButton(text=t["ofis"])], [KeyboardButton(text=t["orqaga"])]], resize_keyboard=True)

til_menu = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="Uzbekcha")], [KeyboardButton(text="Russkiy")], [KeyboardButton(text="Qazaqsha")]], resize_keyboard=True)

def get_til(text):
    if text == "Uzbekcha":
        return "uz"
    if text == "Russkiy":
        return "ru"
    if text == "Qazaqsha":
        return "kz"
    return None

@dp.message(CommandStart())
async def start(message: types.Message, state: FSMContext):
    await state.clear()
    await state.set_state(Buyurtma.til)
    await message.answer("Tilni tanlang / Vyberite yazyk / Tildi tandanyz:", reply_markup=til_menu)

@dp.message(Buyurtma.til)
async def til_tanla(message: types.Message, state: FSMContext):
    til = get_til(message.text or "")
    if not til:
        await message.answer("Tilni tanlang / Vyberite yazyk / Tildi tandanyz:", reply_markup=til_menu)
        return
    await state.update_data(til=til)
    await state.set_state(Buyurtma.ism)
    await message.answer(TEXT[til]["salom"], reply_markup=menu_yasa(til))

@dp.message(F.text.in_({"Buyurtma berish", "Oformit zakaz", "Tapsyrys beru"}))
async def buyurtma_boshlash(message: types.Message, state: FSMContext):
    data = await state.get_data()
    til = data.get("til", "uz")
    await state.set_state(Buyurtma.ism)
    await message.answer(TEXT[til]["ism_sora"], reply_markup=ReplyKeyboardRemove())

@dp.message(Buyurtma.ism)
async def ism_qabul(message: types.Message, state: FSMContext):
    data = await state.get_data()
    til = data.get("til", "uz")
    if message.text in [TEXT[til]["narx"], TEXT[til]["aloqa"], TEXT[til]["haqida"]]:
        await info_handler(message, state)
        return
    await state.update_data(ism=message.text)
    await state.set_state(Buyurtma.telefon)
    kb = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text=TEXT[til]["tel_btn"], request_contact=True)]], resize_keyboard=True)
    await message.answer(TEXT[til]["tel_sora"], reply_markup=kb)

@dp.message(Buyurtma.telefon)
async def tel_qabul(message: types.Message, state: FSMContext):
    data = await state.get_data()
    til = data.get("til", "uz")
    tel = message.contact.phone_number if message.contact else message.text
    await state.update_data(telefon=tel)
    await state.set_state(Buyurtma.manzil)
    await message.answer(TEXT[til]["manzil_sora"], reply_markup=ReplyKeyboardRemove())

@dp.message(Buyurtma.manzil)
async def manzil_qabul(message: types.Message, state: FSMContext):
    data = await state.get_data()
    til = data.get("til", "uz")
    await state.update_data(manzil=message.text)
    await state.set_state(Buyurtma.tur)
    await message.answer(TEXT[til]["tur_sora"], reply_markup=tur_yasa(til))

@dp.message(Buyurtma.tur)
async def tur_qabul(message: types.Message, state: FSMContext):
    data = await state.get_data()
    til = data.get("til", "uz")
    if message.text == TEXT[til]["orqaga"]:
        await state.set_state(Buyurtma.manzil)
        await message.answer(TEXT[til]["manzil_sora"], reply_markup=ReplyKeyboardRemove())
        return
    await state.update_data(tur=message.text)
    await state.set_state(Buyurtma.izoh)
    await message.answer(TEXT[til]["izoh_sora"], reply_markup=ReplyKeyboardRemove())

@dp.message(Buyurtma.izoh)
async def izoh_qabul(message: types.Message, state: FSMContext):
    data = await state.get_data()
    til = data.get("til", "uz")
    await state.update_data(izoh=message.text)
    await message.answer(TEXT[til]["qabul"], reply_markup=menu_yasa(til))
    await state.clear()
    await state.update_data(til=til)
    await state.set_state(Buyurtma.ism)

async def info_handler(message: types.Message, state: FSMContext):
    data = await state.get_data()
    til = data.get("til", "uz")
    t = TEXT[til]
    if message.text == t["narx"]:
        await message.answer(t["narx_txt"], reply_markup=menu_yasa(til))
    elif message.text == t["aloqa"]:
        await message.answer(t["aloqa_txt"], reply_markup=menu_yasa(til))
    elif message.text == t["haqida"]:
        await message.answer(t["haqida_txt"], reply_markup=menu_yasa(til))

@dp.message(F.text)
async def umumiy(message: types.Message, state: FSMContext):
    data = await state.get_data()
    til = data.get("til", "uz")
    t = TEXT[til]
    if message.text in [t["narx"], t["aloqa"], t["haqida"]]:
        await info_handler(message, state)
    else:
        await message.answer(t["menu"], reply_markup=menu_yasa(til))

async def main():
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
