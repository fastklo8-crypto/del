from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command, ChatMemberUpdatedFilter
from aiogram.types import ChatMemberUpdated
import asyncio
bot = Bot(token="7647776049:AAF98vY_Tb6kfhyb1C_pURV3MdcjIib82VU")
dp = Dispatcher()
@dp.message(Command("start"))
async def start_command(message: types.Message):
    await message.answer("ботик працює")
@dp.message()
async def delete_system_messages(message: types.Message):
    if message.new_chat_members or message.left_chat_member:
        try:
            await message.delete()
        except:
            pass
@dp.chat_member(ChatMemberUpdatedFilter(member_status_changed=True))
async def handle_new_member(event: ChatMemberUpdated):
    try:
        await asyncio.sleep(0.5)
        if event.message:
            await bot.delete_message(event.chat.id, event.message.message_id)
        else:
            messages = await bot.get_chat_history(event.chat.id, limit=10)
            for msg in messages:
                if msg.new_chat_members or msg.left_chat_member:
                    await bot.delete_message(event.chat.id, msg.message_id)
                    break
    except Exception as e:
        print(f"Не удалось удалить сообщение: {e}")
    if event.new_chat_member.status in ["member", "administrator", "creator"]:
        try:
            welcome_text = (
                f"👋 Вітаємо в чаті Троєщини, {event.new_chat_member.user.full_name}!\n\n"
                "📢 За спам буде бан.\n"
                "💸 Реклама платна, писати адмінам.\n"
                "🎄 Придбати адмінку до нового року можна зі знижкою 50%."
            )
            await bot.send_message(
                chat_id=event.chat.id,
                text=welcome_text,
                disable_notification=True
            )
        except Exception as e:
            print(f"Ошибка при отправке приветствия: {e}")
    elif event.new_chat_member.status == "left":
        try:
            user_mention = f"@{event.old_chat_member.user.username}" if event.old_chat_member.user.username else event.old_chat_member.user.full_name
            farewell_text = f"😢 Шкода що нас покинув {user_mention}, напишіть їй/йому щоб повернувся!"
            await bot.send_message(
                chat_id=event.chat.id,
                text=farewell_text,
                disable_notification=True
            )
        except Exception as e:
            print(f"Ошибка при отправке прощания: {e}")
async def main():
    print(f"Бот {await bot.me()} запускается...")
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())