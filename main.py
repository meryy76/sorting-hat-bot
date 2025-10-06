
from aiogram import Bot, Dispatcher, types, executor
import asyncio, random

BOT_TOKEN = "ВСТАВ_СВІЙ_ТОКЕН_ТУТ"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

faculties = {
    "Гриффиндор": ["смелость", "честь", "лидерство", "отвага"],
    "Слизерин": ["амбиции", "хитрость", "власть", "решительность"],
    "Когтевран": ["мудрость", "ум", "творчество", "допытливость"],
    "Пуффендуй": ["верность", "честность", "трудолюбие", "доброта"]
}

questions = [
    "✨ Когда ты стоишь перед выбором — следовать правилам или сердцу, что ты выбираешь?",
    "🕯️ Что для тебя важнее: слава, знание, верность или сила?",
    "⚡ Если бы у тебя был выбор — рискнуть всем ради победы или остаться в тени, что бы ты сделал?",
    "📜 Друзья нарушили правила ради тебя. Что ты сделаешь?",
    "🔮 Какая черта в тебе сильнее всего?"
]

answers = {}

async def send_delayed(message, text, delay=1.5):
    for part in text.split("\n"):
        await message.answer(part)
        await asyncio.sleep(delay)

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    answers[message.from_user.id] = []
    await send_delayed(message, "🎩 *Ах... новое лицо под сводами Хогвартса...*", 2)
    await send_delayed(message, "Я вижу любопытство... и немного тревоги.\nОтветь мне честно — и я услышу, кто ты на самом деле.", 2)
    await message.answer(questions[0])

@dp.message_handler(lambda msg: msg.from_user.id in answers)
async def handle_answer(message: types.Message):
    user_id = message.from_user.id
    user_answers = answers[user_id]
    user_answers.append(message.text.lower())

    if len(user_answers) < len(questions):
        await asyncio.sleep(1.5)
        await message.answer(questions[len(user_answers)])
    else:
        await send_delayed(message, "Хмм... дай-ка подумать...", 2)
        await asyncio.sleep(2)

        scores = {f: 0 for f in faculties}
        for f, traits in faculties.items():
            for ans in user_answers:
                if any(trait in ans for trait in traits):
                    scores[f] += 1

        result = max(scores, key=scores.get)
        await send_delayed(message, f"🎩 О, ясно всё!\nТы принадлежишь к факультету *{result}!* 🪄", 2)
        del answers[user_id]

if __name__ == "__main__":
    print("✨ Бот запущен. Добро пожаловать в Хогвартс!")
    executor.start_polling(dp, skip_updates=True)
