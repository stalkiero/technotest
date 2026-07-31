from aiogram.types import CallbackQuery
from aiogram.exceptions import TelegramBadRequest


async def close_menu(call: CallbackQuery) -> None:
    """Прибирає inline-клавіатуру з попереднього повідомлення-меню,
    щоб користувач не міг натиснути застарілі кнопки, і щоб нове
    повідомлення (звіт, картка тощо) завжди приходило окремо."""
    try:
        await call.message.edit_reply_markup(reply_markup=None)
    except TelegramBadRequest:
        pass
