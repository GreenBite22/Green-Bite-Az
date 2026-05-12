import telebot
from telebot import types

TOKEN = "8712980796:AAFX7yX2tfyvrxk1nuHx_yXf3Bz3lJ0g8U0"
ADMIN_ID = 6679555808
CARD_NUMBER = "4127211220196250"

bot = telebot.TeleBot(TOKEN)

users = {}

DAY_PRICES = {
    "S": 25,
    "M": 30,
    "L": 35
}

WEEK_PRICES = {
    "S": 157,
    "M": 189,
    "L": 220
}

MONTH_PRICES = {
    "S": 520,
    "M": 624,
    "L": 728
}

DETOX_PRICES = {
    "1 день": 35,
    "3 дня": 99,
    "5 дней": 149,
    "1 gün": 35,
    "3 gün": 99,
    "5 gün": 149
}


@bot.message_handler(commands=['start'])
def start(message):

    username = message.from_user.username
    first_name = message.from_user.first_name
    user_id = message.chat.id

    report = f"""
👀 НОВОЕ ПОСЕЩЕНИЕ БОТА

👤 Имя: {first_name}
📎 Username: @{username}
🆔 ID: {user_id}
"""

    try:
        bot.send_message(ADMIN_ID, report)
    except:
        pass

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

    ru = types.KeyboardButton("Русский 🇷🇺")
    az = types.KeyboardButton("Azərbaycan 🇦🇿")

    markup.add(ru, az)

    bot.send_message(
        message.chat.id,
        "Выберите язык / Dil seçin",
        reply_markup=markup
    )


@bot.message_handler(func=lambda m: m.text in ["Русский 🇷🇺", "Azərbaycan 🇦🇿"])
def language(message):

    users[message.chat.id] = {}

    if message.text == "Русский 🇷🇺":

        users[message.chat.id]["lang"] = "ru"

        text = f"""
🥗 GREEN BITE

📦 ПАКЕТЫ

🥗 S PACKAGE
• 1000 kcal
• 4 блюда
• {DAY_PRICES['S']} AZN / день
• Неделя: {WEEK_PRICES['S']} AZN
• Месяц: {MONTH_PRICES['S']} AZN

🍱 M PACKAGE
• 1500 kcal
• 5 блюд
• {DAY_PRICES['M']} AZN / день
• Неделя: {WEEK_PRICES['M']} AZN
• Месяц: {MONTH_PRICES['M']} AZN

🥩 L PACKAGE
• 2000 kcal
• 6 блюд
• {DAY_PRICES['L']} AZN / день
• Неделя: {WEEK_PRICES['L']} AZN
• Месяц: {MONTH_PRICES['L']} AZN

🍋 DETOX PACK

• 1 день — 35 AZN
• 3 дня — 99 AZN
• 5 дней — 149 AZN

🔥 Скидка 10% на недельные пакеты
🔥 Скидка 20% на месячные пакеты

❌ В воскресенье доставки нет
"""

        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

        markup.add("S")
        markup.add("M")
        markup.add("L")
        markup.add("DETOX")
        markup.add("📞 Support")

        bot.send_message(
            message.chat.id,
            text,
            reply_markup=markup
        )

    else:

        users[message.chat.id]["lang"] = "az"

        text = f"""
🥗 GREEN BITE

📦 PAKETLƏR

🥗 S PACKAGE
• 1000 kcal
• 4 yemək
• {DAY_PRICES['S']} AZN / gün
• Həftəlik: {WEEK_PRICES['S']} AZN
• Aylıq: {MONTH_PRICES['S']} AZN

🍱 M PACKAGE
• 1500 kcal
• 5 yemək
• {DAY_PRICES['M']} AZN / gün
• Həftəlik: {WEEK_PRICES['M']} AZN
• Aylıq: {MONTH_PRICES['M']} AZN

🥩 L PACKAGE
• 2000 kcal
• 6 yemək
• {DAY_PRICES['L']} AZN / gün
• Həftəlik: {WEEK_PRICES['L']} AZN
• Aylıq: {MONTH_PRICES['L']} AZN

🍋 DETOX PACK

• 1 gün — 35 AZN
• 3 gün — 99 AZN
• 5 gün — 149 AZN

🔥 Həftəlik paketlərə 10% endirim
🔥 Aylıq paketlərə 20% endirim

❌ Bazar günü çatdırılma yoxdur
"""

        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

        markup.add("S")
        markup.add("M")
        markup.add("L")
        markup.add("DETOX")
        markup.add("📞 Support")

        bot.send_message(
            message.chat.id,
            text,
            reply_markup=markup
        )


@bot.message_handler(func=lambda m: m.text == "📞 Support")
def support(message):

    markup = types.InlineKeyboardMarkup()

    telegram_btn = types.InlineKeyboardButton(
        "Telegram Support",
        url="https://t.me/greenbitesupport"
    )

    markup.add(telegram_btn)

    bot.send_message(
        message.chat.id,
        "📞 Green Bite Support",
        reply_markup=markup
    )


@bot.message_handler(func=lambda m: m.text in ["S", "M", "L", "DETOX"])
def package(message):

    users[message.chat.id]["package"] = message.text

    lang = users[message.chat.id]["lang"]

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

    if message.text == "DETOX":

        if lang == "ru":

            markup.add("1 день")
            markup.add("3 дня")
            markup.add("5 дней")

            bot.send_message(
                message.chat.id,
                "Выберите detox пакет:",
                reply_markup=markup
            )

        else:

            markup.add("1 gün")
            markup.add("3 gün")
            markup.add("5 gün")

            bot.send_message(
                message.chat.id,
                "Detox paket seçin:",
                reply_markup=markup
            )

    else:

        if lang == "ru":

            markup.add("На день")
            markup.add("На неделю")
            markup.add("На месяц")

            bot.send_message(
                message.chat.id,
                "Выберите тариф:",
                reply_markup=markup
            )

        else:

            markup.add("1 günlük")
            markup.add("1 həftəlik")
            markup.add("1 aylıq")

            bot.send_message(
                message.chat.id,
                "Tarif seçin:",
                reply_markup=markup
            )


@bot.message_handler(func=lambda m: m.text in [
    "На день",
    "На неделю",
    "На месяц",
    "1 günlük",
    "1 həftəlik",
    "1 aylıq",
    "1 день",
    "3 дня",
    "5 дней",
    "1 gün",
    "3 gün",
    "5 gün"
])
def tariff(message):

    users[message.chat.id]["tariff"] = message.text

    lang = users[message.chat.id]["lang"]

    if lang == "ru":
        bot.send_message(message.chat.id, "Введите ваше имя:")
    else:
        bot.send_message(message.chat.id, "Adınızı daxil edin:")

    bot.register_next_step_handler(message, get_name)


def get_name(message):

    users[message.chat.id]["name"] = message.text

    lang = users[message.chat.id]["lang"]

    if lang == "ru":
        bot.send_message(message.chat.id, "Введите номер телефона:")
    else:
        bot.send_message(message.chat.id, "Telefon nömrənizi daxil edin:")

    bot.register_next_step_handler(message, get_phone)


def get_phone(message):

    users[message.chat.id]["phone"] = message.text

    lang = users[message.chat.id]["lang"]

    if lang == "ru":

        bot.send_message(
            message.chat.id,
            "Есть ли у вас аллергии? Если нет — напишите Нет"
        )

    else:

        bot.send_message(
            message.chat.id,
            "Allergiyanız varmı? Yoxdursa — Yox yazın"
        )

    bot.register_next_step_handler(message, get_allergy)


def get_allergy(message):

    users[message.chat.id]["allergy"] = message.text

    lang = users[message.chat.id]["lang"]

    if lang == "ru":
        bot.send_message(message.chat.id, "Введите адрес доставки:")
    else:
        bot.send_message(message.chat.id, "Çatdırılma ünvanını daxil edin:")

    bot.register_next_step_handler(message, get_address)


def get_address(message):

    users[message.chat.id]["address"] = message.text

    lang = users[message.chat.id]["lang"]

    if lang == "ru":

        bot.send_message(
            message.chat.id,
            "Введите промокод или напишите НЕТ"
        )

    else:

        bot.send_message(
            message.chat.id,
            "Promo kod daxil edin və ya YOX yazın"
        )

    bot.register_next_step_handler(message, get_promo)


def get_promo(message):

    users[message.chat.id]["promo"] = message.text

    lang = users[message.chat.id]["lang"]

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

    if lang == "ru":

        markup.add("Утро 8:00 - 10:00")
        markup.add("Вечер 18:00 - 22:00")

        bot.send_message(
            message.chat.id,
            "Выберите время доставки:",
            reply_markup=markup
        )

    else:

        markup.add("Səhər 8:00 - 10:00")
        markup.add("Axşam 18:00 - 22:00")

        bot.send_message(
            message.chat.id,
            "Çatdırılma vaxtını seçin:",
            reply_markup=markup
        )

    bot.register_next_step_handler(message, get_delivery)


def get_delivery(message):

    users[message.chat.id]["delivery"] = message.text

    lang = users[message.chat.id]["lang"]

    faq = """
📌 FAQ / ВАЖНАЯ ИНФОРМАЦИЯ

• Заморозка пакета невозможна
• С даты оплаты начинается подписка
• Доставка выполняется ежедневно кроме воскресенья
• Клиент обязан отвечать курьеру во время доставки
• При повторной доставке взимается дополнительная оплата курьерской службы
• Пакеты выдаются на время подписки
• После окончания подписки пакеты должны быть возвращены
• В последние дни подписки с вами свяжутся для удобного времени возврата пакетов
"""

    bot.send_message(message.chat.id, faq)

    if lang == "ru":

        bot.send_message(
            message.chat.id,
            f"""
💳 Оплата заказа

Номер карты ABB:

{CARD_NUMBER}

После оплаты отправьте скриншот чека сюда.
"""
        )

    else:

        bot.send_message(
            message.chat.id,
            f"""
💳 Ödəniş məlumatı

ABB kart nömrəsi:

{CARD_NUMBER}

Ödəniş etdikdən sonra screenshot göndərin.
"""
        )


@bot.message_handler(content_types=['photo'])
def photo(message):

    try:

        if message.chat.id not in users:
            return

        data = users[message.chat.id]

        package = data["package"]

        if package == "DETOX":

            price = DETOX_PRICES[data["tariff"]]

        elif data["tariff"] in ["На день", "1 günlük"]:

            price = DAY_PRICES[package]

        elif data["tariff"] in ["На неделю", "1 həftəlik"]:

            price = WEEK_PRICES[package]

        else:

            price = MONTH_PRICES[package]

        caption = f"""
🛒 НОВЫЙ ЗАКАЗ

📦 Пакет: {data['package']}

💰 Тариф: {data['tariff']}

💵 Сумма: {price} AZN

👤 Имя: {data['name']}

📞 Телефон: {data['phone']}

⚠️ Аллергии: {data['allergy']}

🎁 Промокод: {data['promo']}

📍 Адрес: {data['address']}

⏰ Доставка: {data['delivery']}

🆔 ID: {message.chat.id}
"""

        bot.send_photo(
            ADMIN_ID,
            message.photo[-1].file_id,
            caption=caption
        )

        markup = types.InlineKeyboardMarkup()

        confirm = types.InlineKeyboardButton(
            "✅ Подтвердить заказ",
            callback_data=f"confirm_{message.chat.id}"
        )

        markup.add(confirm)

        bot.send_message(
            ADMIN_ID,
            "Нажмите кнопку для подтверждения заказа",
            reply_markup=markup
        )

        if data["lang"] == "ru":

            bot.send_message(
                message.chat.id,
                "✅ Скриншот отправлен администратору."
            )

        else:

            bot.send_message(
                message.chat.id,
                "✅ Screenshot administratora göndərildi."
            )

    except Exception as e:
        print(e)


@bot.callback_query_handler(func=lambda call: call.data.startswith("confirm_"))
def confirm_order(call):

    user_id = int(call.data.split("_")[1])

    bot.send_message(
        user_id,
        "✅ Ваш заказ подтвержден администратором!"
    )

    bot.answer_callback_query(
        call.id,
        "Заказ подтвержден"
    )


print("Бот запущен...")

bot.infinity_polling()




