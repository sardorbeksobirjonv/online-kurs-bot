import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.exceptions import TelegramBadRequest

# 🔑 TOKEN VA ADMIN ID
BOT_TOKEN = "8213546361:AAGcM_1eDPiocygDgVgrpKjucpKim3bH8ho"  # bu yerga haqiqiy tokenni yoz
ADMIN_ID = 7752032178  # o'z Telegram ID'ingni yoz

# 🔗 Kanallar ro'yxati
CHANNELS = [
    "@online_kursllar",
    "@dev_spacce"
]

# 🔗 Kurs kanali linki
COURSE_LINK = "https://t.me/online_kursllar"

# 🔹 Bot va Dispatcher
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# 🔹 Obunani tekshiruvchi funksiya
async def is_subscribed(user_id: int) -> bool:
    for channel in CHANNELS:
        try:
            chat_member = await bot.get_chat_member(chat_id=channel, user_id=user_id)
            if chat_member.status not in ["member", "administrator", "creator"]:
                return False
        except TelegramBadRequest:
            return False
    return True


# 🔹 /start komandasi
@dp.message(CommandStart())
async def start_command(message: types.Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✅ Obuna bo‘ldim", callback_data="check_subs")]
        ]
    )

    text = (
        "👋 <b>Assalomu alaykum!</b>\n\n"
        "📚 Iltimos, quyidagi kanallarga obuna bo‘ling:\n\n"
        "1️⃣ <a href='https://t.me/online_kursllar'>@online_kursllar</a>\n"
        "2️⃣ <a href='https://t.me/dev_spacce'>@dev_spacce</a>\n\n"
        "Obuna bo‘lgach, <b>✅ Obuna bo‘ldim</b> tugmasini bosing."
    )
    await message.answer(text, reply_markup=keyboard, parse_mode="HTML")


# 🔹 Obunani tekshirish tugmasi
@dp.callback_query(F.data == "check_subs")
async def check_subs(callback: types.CallbackQuery):
    user = callback.from_user

    if await is_subscribed(user.id):
        join_btn = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="🎓 Kursga qo‘shilish", callback_data="join_course")]
            ]
        )
        await callback.message.edit_text(
            "🎉 <b>Ajoyib!</b>\n\n"
            "Siz barcha kanallarga obuna bo‘ldingiz ✅\n"
            "Endi quyidagi tugma orqali kursga qo‘shilishingiz mumkin 👇",
            reply_markup=join_btn,
            parse_mode="HTML"
        )
    else:
        await callback.answer("❌ Siz hali barcha kanallarga obuna bo‘lmadingiz!", show_alert=True)


# 🔹 Kursga qo‘shilish
@dp.callback_query(F.data == "join_course")
async def join_course(callback: types.CallbackQuery):
    user = callback.from_user

    msg = (
         f"🎓 <b>Siz kursga muvaffaqiyatli qo‘shildingiz!</b>\n\n"
    f"📚 Bizda quyidagi yo‘nalishlar mavjud:\n"
    f"• 💻 Frontend dasturlash — HTML, CSS, JavaScript\n"
    f"• 🖥 Backend dasturlash — Python, PostgreSQL\n"
    f"• 🧠 Mobil ilovalar yaratish\n"
    f"• 🇬🇧 Ingliz tili kursi\n\n"
    f"🚀 Har bir yo‘nalish bo‘yicha real loyihalar va amaliy topshiriqlar mavjud!\n\n"
    f"👉 <a href='{COURSE_LINK}'>Online Kurslar kanaliga o‘tish</a>"
    )
    await callback.message.edit_text(msg, parse_mode="HTML")

    # 🔔 Admin uchun xabar
    admin_msg = (
        f"👤 <b>Yangi foydalanuvchi kursga qo‘shildi!</b>\n\n"
        f"🪪 Ism: <b>{user.full_name}</b>\n"
        f"🆔 ID: <code>{user.id}</code>\n"
        f"📞 Username: @{user.username if user.username else 'yo‘q'}"
    )
    try:
        await bot.send_message(ADMIN_ID, admin_msg, parse_mode="HTML")
    except TelegramBadRequest:
        pass


# 🔹 Botni ishga tushirish
async def main():
    print("🤖 Bot ishga tushdi...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
