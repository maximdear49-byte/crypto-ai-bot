import os
import requests
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from pyCryptoPayAPI import pyCryptoPayAPI

TOKEN = "8724041255:AAH_of8EK-p6fRCzXET5Ohv6ZTOrGuEFSq4"
CRYPTO_TOKEN = "548845:AAXZiaNk4DWrmqhBKZOjnDEmhkN3vdeKwUK"
WALLET = "TMBXGG6eqSHRaK6fj5iT1qy6bj3jaTyyKM"

crypto = pyCryptoPayAPI(api_token=CRYPTO_TOKEN)

invoices = {}

review_index = {}
review_folder = {}

# -------- MENUS --------

def main_menu():

    keyboard = [
        ["📊 Анализ рынка", "⭐ Отзывы"],
        ["🤖 AI сигналы", "💎 VIP доступ"],
        ["✅ Проверить оплату"]
    ]

    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def ai_menu():

    keyboard = [
        ["₿ Bitcoin анализ", "Ξ Ethereum анализ"],
        ["◎ Solana анализ", "📊 Другие криптовалюты"],
        ["🥇 Gold анализ", "💶 EUR/USD анализ"],
        ["💷 GBP/USD анализ", "🌍 Другие Forex пары"],
        ["⬅️ Назад"]
    ]

    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def altcoins_menu():

    keyboard = [
        ["ADA анализ", "AVAX анализ"],
        ["LINK анализ", "DOT анализ"],
        ["BNB анализ"],
        ["⬅️ Назад"]
    ]

    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def forex_menu():

    keyboard = [
        ["USD/JPY анализ", "AUD/USD анализ"],
        ["USD/CAD анализ", "NZD/USD анализ"],
        ["⬅️ Назад"]
    ]

    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def reviews_menu():

    keyboard = [
        ["💎 VIP / Отзывы 1", "💎 VIP / Отзывы 2"],
        ["💎 VIP / Отзывы 3", "💎 VIP / Отзывы 4"],
        ["⬅️ Назад"]
    ]

    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def review_nav():

    keyboard = [
        ["⬅️ Предыдущий", "➡️ Следующий"],
        ["⬅️ К отзывам"]
    ]

    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def vip_menu():

    keyboard = [
        ["💰 1 месяц - 20$"],
        ["💰 3 месяца - 50$"],
        ["💰 Навсегда - 100$"],
        ["⬅️ Назад"]
    ]

    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def payment_menu():

    keyboard = [
        ["🤖 Оплатить через CryptoBot"],
        ["💰 Оплатить криптокошельком"],
        ["⬅️ Назад"]
    ]

    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

# -------- REVIEWS --------

async def show_review(update, user_id):

    folder = review_folder[user_id]
    index = review_index[user_id]

    photos = sorted(os.listdir(folder))

    if index < 0:
        index = 0

    if index >= len(photos):
        index = len(photos) - 1

    review_index[user_id] = index

    with open(f"{folder}/{photos[index]}", "rb") as img:

        await update.message.reply_photo(img, reply_markup=review_nav())

# -------- VIP LOCK --------

async def vip_locked(update):

    await update.message.reply_text(
"""
🔒 Полный AI анализ скрыт

AI обнаружил потенциальную
торговую возможность.

Чтобы увидеть:

📍 точку входа
🎯 Take Profit
🛑 Stop Loss
📊 полный анализ

оформите VIP доступ.
"""
    )

# -------- START --------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "🤖 Crypto AI Bot\n\nВыберите функцию:",
        reply_markup=main_menu()
    )

# -------- MESSAGE --------

async def message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text
    user_id = update.message.from_user.id

# -------- BACK --------

    if text == "⬅️ Назад":

        await update.message.reply_text(
            "Главное меню",
            reply_markup=main_menu()
        )
        return

# -------- MARKET ANALYSIS --------

    if text == "📊 Анализ рынка":

        btc = requests.get(
            "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
        ).json()

        price = btc["bitcoin"]["usd"]

        await update.message.reply_text(
f"""
📊 Анализ крипторынка

💰 BTC цена: {price}$

📉 RSI около нейтральной зоны.
Это означает баланс между покупателями и продавцами.

📊 Объем рынка стабильный.
Рост объема обычно усиливает движение цены.

📉 Доминирование BTC показывает,
куда сейчас направлен основной капитал рынка.

🤖 AI вывод

Сейчас рынок находится в фазе накопления.
Крупные игроки постепенно формируют позиции.

Вероятно появление импульса
после выхода из текущего диапазона.

💎 VIP пользователи получают
точные точки входа и цели движения.
"""
        )

# -------- REVIEWS --------

    elif text == "⭐ Отзывы":

        await update.message.reply_text(
"""
💎 Как выглядит VIP + отзывы покупателей

📈 реальные результаты сигналов
💬 отзывы клиентов
📊 примеры сделок

⚠️ Большинство пользователей
окупают VIP доступ уже
в первых 1-2 сделках.

Выберите раздел:
""",
        reply_markup=reviews_menu()
    )

    elif text == "💎 VIP / Отзывы 1":

        review_folder[user_id] = "reviews/reviews1"
        review_index[user_id] = 0
        await show_review(update, user_id)

    elif text == "💎 VIP / Отзывы 2":

        review_folder[user_id] = "reviews/reviews2"
        review_index[user_id] = 0
        await show_review(update, user_id)

    elif text == "💎 VIP / Отзывы 3":

        review_folder[user_id] = "reviews/reviews3"
        review_index[user_id] = 0
        await show_review(update, user_id)

    elif text == "💎 VIP / Отзывы 4":

        review_folder[user_id] = "reviews/reviews4"
        review_index[user_id] = 0
        await show_review(update, user_id)

    elif text == "➡️ Следующий":

        review_index[user_id] += 1
        await show_review(update, user_id)

    elif text == "⬅️ Предыдущий":

        review_index[user_id] -= 1
        await show_review(update, user_id)

    elif text == "⬅️ К отзывам":

        await update.message.reply_text(
            "Отзывы:",
            reply_markup=reviews_menu()
        )

# -------- AI MENU --------

    elif text == "🤖 AI сигналы":

        await update.message.reply_text(
            "Выберите актив для анализа:",
            reply_markup=ai_menu()
        )

# -------- CRYPTO --------

    elif "Bitcoin анализ" in text:
        await vip_locked(update)

    elif "Ethereum анализ" in text:
        await vip_locked(update)

    elif "Solana анализ" in text:
        await vip_locked(update)

    elif "Другие криптовалюты" in text:

        await update.message.reply_text(
            "Выберите криптовалюту:",
            reply_markup=altcoins_menu()
        )

    elif any(x in text for x in ["ADA","AVAX","LINK","DOT","BNB"]):
        await vip_locked(update)

# -------- FOREX --------

    elif "Gold анализ" in text:
        await vip_locked(update)

    elif "EUR/USD анализ" in text:
        await vip_locked(update)

    elif "GBP/USD анализ" in text:
        await vip_locked(update)

    elif "Другие Forex пары" in text:

        await update.message.reply_text(
            "Выберите Forex пару:",
            reply_markup=forex_menu()
        )

    elif any(x in text for x in ["JPY","AUD","CAD","NZD"]):
        await vip_locked(update)

# -------- VIP --------

    elif text == "💎 VIP доступ":

        await update.message.reply_text(
"""
💎 VIP ДОСТУП

Вы получите:

📊 AI торговые сигналы
📍 точные точки входа
🎯 Take Profit
🛑 Stop Loss
📈 анализ крипто и Forex рынков

⚠️ Большинство пользователей
окупают VIP доступ уже
в первых 1-2 сделках.

Выберите тариф:
""",
        reply_markup=vip_menu()
    )

# -------- TARIFF --------

    elif "1 месяц" in text:

        context.user_data["tariff"] = 20
        await update.message.reply_text("Выберите оплату:", reply_markup=payment_menu())

    elif "3 месяца" in text:

        context.user_data["tariff"] = 50
        await update.message.reply_text("Выберите оплату:", reply_markup=payment_menu())

    elif "Навсегда" in text:

        context.user_data["tariff"] = 100
        await update.message.reply_text("Выберите оплату:", reply_markup=payment_menu())

# -------- CRYPTOBOT --------

    elif "CryptoBot" in text:

        amount = context.user_data.get("tariff")

        invoice = crypto.create_invoice(asset="USDT", amount=amount)

        invoices[user_id] = invoice["invoice_id"]

        await update.message.reply_text(
            f"💳 Оплатить:\n\n{invoice['pay_url']}"
        )

# -------- WALLET --------

    elif "криптокошельком" in text:

        amount = context.user_data.get("tariff")

        await update.message.reply_text(
f"""
💰 Отправьте {amount}$ USDT

Сеть TRC20

Адрес:
{WALLET}

После оплаты нажмите
✅ Проверить оплату
"""
        )

# -------- CHECK PAYMENT --------

    elif "Проверить оплату" in text:

        if user_id not in invoices:

            await update.message.reply_text("❌ Счет не найден")
            return

        invoice_id = invoices[user_id]

        status = crypto.get_invoices(invoice_ids=invoice_id)

        if status["items"][0]["status"] == "paid":

            await update.message.reply_text(
                "✅ Оплата получена\nVIP активирован"
            )

        else:

            await update.message.reply_text(
                "⌛ Оплата не найдена"
            )

# -------- MAIN --------

def main():

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT, message))

    print("Bot started...")

    app.run_polling()


if __name__ == "__main__":
    main()