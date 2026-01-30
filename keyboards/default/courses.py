from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

courses_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="💻 Python Backend")],
        [KeyboardButton(text="🌐 Frontend (React)")],
        [KeyboardButton(text="📱 Android Development")],
        [KeyboardButton(text="📊 Data Analytics")],
        [KeyboardButton(text="⬅️ Back")]
    ],
    resize_keyboard=True
)