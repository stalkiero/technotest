import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import ErrorEvent

from config import BOT_TOKEN
from handlers import start, journal, report, clear, homework

log = logging.getLogger(__name__)


async def main():
    logging.basicConfig(level=logging.INFO)

    bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher(storage=MemoryStorage())

    dp.include_router(start.router)
    dp.include_router(journal.router)
    dp.include_router(report.router)
    dp.include_router(clear.router)
    dp.include_router(homework.router)

    @dp.errors()
    async def on_error(event: ErrorEvent):
        # Ловимо будь-яку необроблену помилку в хендлерах, щоб бот ніколи не
        # "зависав" мовчки для користувача — логуємо і, за можливості,
        # повідомляємо про збій.
        log.exception("Unhandled error while processing update", exc_info=event.exception)
        upd = event.update
        chat_id = None
        if upd.message:
            chat_id = upd.message.chat.id
        elif upd.callback_query and upd.callback_query.message:
            chat_id = upd.callback_query.message.chat.id
        if chat_id:
            try:
                await bot.send_message(
                    chat_id,
                    "⚠️ Сталася технічна помилка. Спробуйте ще раз або поверніться в головне меню (/start).",
                )
            except Exception:
                pass
        return True

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
