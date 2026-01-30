from aiogram import Router, types, F

from keyboards.default.user import user_main_menu
from keyboards.default.courses import courses_menu

router = Router()


# 🎓 Courses bosilganda
@router.message(F.text == "🎓 Courses")
async def courses_handler(message: types.Message):
    text = "📚 Bizning mavjud kurslar:"
    await message.answer(text=text, reply_markup=courses_menu)


@router.message(F.text == "💻 Python Backend")
async def python_course(message: types.Message):
    await message.answer(
        "💻 *Python Backend*\n\n"
        "— Python\n"
        "— Django / FastAPI\n"
        "— PostgreSQL\n"
        "— Real loyihalar",
        parse_mode="Markdown"
    )


@router.message(F.text == "🌐 Frontend (React)")
async def frontend_course(message: types.Message):
    await message.answer(
        "🌐 *Frontend (React)*\n\n"
        "— HTML, CSS, JavaScript\n"
        "— React.js\n"
        "— API bilan ishlash",
        parse_mode="Markdown"
    )


@router.message(F.text == "📱 Android Development")
async def android_course(message: types.Message):
    await message.answer(
        "📱 *Android Development*\n\n"
        "— Kotlin\n"
        "— Android Studio\n"
        "— Mobil ilovalar",
        parse_mode="Markdown"
    )


@router.message(F.text == "📊 Data Analytics")
async def data_course(message: types.Message):
    await message.answer(
        "📊 *Data Analytics*\n\n"
        "— Excel\n"
        "— SQL\n"
        "— Python\n"
        "— Data vizualizatsiya",
        parse_mode="Markdown"
    )


# ⬅️ Back
@router.message(F.text == "⬅️ Back")
async def back_handler(message: types.Message):
    await message.answer("🏠 Bosh menyu", reply_markup=user_main_menu)


# ☎️ Contacts bosilganda
@router.message(F.text == "☎️ Contacts")
async def contacts_handler(message: types.Message):
    await message.answer(
        "📍 *Najot Ta’lim filiallari*\n\n"
        "🏢 Chilonzor:\n📞 +998 71 200 00 01\n\n"
        "🏢 Yunusobod:\n📞 +998 71 200 00 02\n\n"
        "🏢 Sergeli:\n📞 +998 71 200 00 03\n\n"
        "🏢 Samarqand:\n📞 +998 66 200 00 04",
        parse_mode="Markdown"
    )