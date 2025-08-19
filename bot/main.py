import asyncio, os, httpx
from aiogram import Bot, Dispatcher
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart, Command

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
API_BASE = os.getenv("API_BASE","http://web:8000")

bot = Bot(BOT_TOKEN); dp = Dispatcher()

@dp.message(CommandStart())
async def start(m: Message):
    await m.answer("👟 /catalog — 5 товарів, /buy — демо Stripe")

@dp.message(Command("catalog"))
async def catalog(m: Message):
    async with httpx.AsyncClient(timeout=10) as c:
        d=(await c.get(f"{API_BASE}/api/public/products/?ordering=-id")).json()
    for p in d[:5]:
        kb=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Купити (демо)", callback_data="buy_demo")]])
        if p.get('images'):
            await m.answer_photo(p['images'][0]['url'], caption=p['title'], reply_markup=kb)
        else:
            await m.answer(p['title'], reply_markup=kb)

@dp.message(Command("buy"))
async def buy_demo(m: Message):
    payload={"items":[{"variant_id":1,"qty":1}], "tg_user_id":m.from_user.id,
             "success_url":"http://localhost:8000/success","cancel_url":"http://localhost:8000/cancel"}
    async with httpx.AsyncClient(timeout=10) as c:
        r=await c.post(f"{API_BASE}/api/public/checkout/", json=payload)
    if r.status_code!=200:
        return await m.answer("Не вдалося створити оплату (перевір variant_id=1)")
    url=r.json()['checkout_url']
    kb=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Оплатити", url=url)]])
    await m.answer("Перейди за посиланням для оплати:", reply_markup=kb)

async def main(): await dp.start_polling(bot)
if __name__ == "__main__": asyncio.run(main())
