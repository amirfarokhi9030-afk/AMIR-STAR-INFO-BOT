
import os
import logging

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    BotCommand
)

from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)


# ==========================================
# AMIR FRK | DIGITAL IDENTITY
# Version 2.1
# ==========================================

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN environment variable is missing.")

WEBSITE_URL = "https://amir-frk-website.skyhost.tech/"


logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

logger = logging.getLogger("AMIR_FRK")

LANG = {}


# ==========================================
# SOCIAL ACCOUNTS
# ==========================================

SOCIAL = {
    "telegram": "@Amir_Farokhi9030",
    "youtube": "@Amir.farokhi_gamer",
    "psn": "AMIR_STAR-9030",
    "rubika": "@Amir_Farokhi9030",
    "eitaa": "@Amir_Farokhi9030"
}


# ==========================================
# LANGUAGE DATA
# ==========================================

DATA = {

    "fa": {

        "welcome": (
            "🌐 AMIR FRK\n"
            "PERSONAL DIGITAL IDENTITY\n\n"
            "به مرکز رسمی حضور دیجیتال امیر خوش آمدید.\n\n"
            "در اینجا می‌توانید اطلاعات شخصی، "
            "حوزه‌های فعالیت و حساب‌های رسمی را مشاهده کنید.\n\n"
            "یک بخش را انتخاب کنید:"
        ),

        "profile": "👤 معرفی شخصی",
        "fields": "🌐 حوزه‌های فعالیت",
        "social": "🔗 شبکه‌های اجتماعی",
        "about": "ℹ️ درباره AMIR FRK",
        "website": "🌍 وب‌سایت رسمی",
        "language": "🌍 تغییر زبان",
        "home": "🏠 صفحه اصلی",
        "back": "⬅️ بازگشت",

        "website_text": (
            "🌍 وب‌سایت رسمی AMIR FRK\n\n"
            "برای مشاهده وب‌سایت و حضور دیجیتال رسمی، "
            "روی دکمه زیر بزنید:"
        ),

        "profile_text": (
            "👤 AMIR FRK\n\n"
            "نام: امیر\n"
            "شناسه دیجیتال: AMIR FRK\n"
            "وضعیت: دانش‌آموز\n\n"
            "حضور دیجیتال با تمرکز بر فناوری، "
            "علوم و توسعه ایده‌های خلاقانه."
        ),

        "fields_text": (
            "🌐 حوزه‌های فعالیت\n\n"
            "💻 Technology & Computer Science\n\n"
            "🤖 Artificial Intelligence\n\n"
            "🎮 Game Development\n\n"
            "🧮 Physics & Mathematics\n\n"
            "🚀 Space Science & Astronomy\n\n"
            "🌌 Virtual World Design"
        ),

        "social_text": (
            "🔗 AMIR FRK | SOCIAL HUB\n\n"
            "از طریق حساب‌های زیر می‌توانید "
            "حضور دیجیتال من را دنبال کنید.\n\n"
            "یکی از پلتفرم‌ها را انتخاب کنید:"
        ),

        "about_text": (
            "ℹ️ ABOUT AMIR FRK\n\n"
            "AMIR FRK یک هویت دیجیتال شخصی "
            "برای معرفی فعالیت‌ها و حضور آنلاین است.\n\n"
            "زمینه‌های اصلی:\n"
            "Technology • AI • Science • Gaming\n\n"
            "DREAM BIG. BUILD BIGGER."
        ),

        "psn_text": (
            "🎮 PLAYSTATION NETWORK\n\n"
            "PSN ID:\n"
            "AMIR_STAR-9030"
        ),

        "language_text": "🌍 زبان موردنظر را انتخاب کنید:",

        "help_text": (
            "راهنمای AMIR FRK\n\n"
            "/start - صفحه اصلی\n"
            "/profile - معرفی شخصی\n"
            "/fields - حوزه‌های فعالیت\n"
            "/social - شبکه‌های اجتماعی\n"
            "/about - درباره من\n"
            "/website - وب‌سایت رسمی\n"
            "/language - تغییر زبان\n"
            "/help - راهنما"
        ),

        "unknown": "این بخش در دسترس نیست."
    },


    "en": {

        "welcome": (
            "🌐 AMIR FRK\n"
            "PERSONAL DIGITAL IDENTITY\n\n"
            "Welcome to Amir's official digital hub.\n\n"
            "Explore personal information, "
            "fields of activity and official accounts.\n\n"
            "Select a section:"
        ),

        "profile": "👤 Personal Profile",
        "fields": "🌐 Fields of Activity",
        "social": "🔗 Social Media",
        "about": "ℹ️ About AMIR FRK",
        "website": "🌍 Official Website",
        "language": "🌍 Change Language",
        "home": "🏠 Main Menu",
        "back": "⬅️ Back",

        "website_text": (
            "🌍 AMIR FRK Official Website\n\n"
            "Visit the official website and explore "
            "the digital identity hub using the button below:"
        ),

        "profile_text": (
            "👤 AMIR FRK\n\n"
            "Name: Amir\n"
            "Digital Identity: AMIR FRK\n"
            "Status: Student\n\n"
            "Digital presence focused on technology, "
            "science and creative ideas."
        ),

        "fields_text": (
            "🌐 FIELDS OF ACTIVITY\n\n"
            "💻 Technology & Computer Science\n\n"
            "🤖 Artificial Intelligence\n\n"
            "🎮 Game Development\n\n"
            "🧮 Physics & Mathematics\n\n"
            "🚀 Space Science & Astronomy\n\n"
            "🌌 Virtual World Design"
        ),

        "social_text": (
            "🔗 AMIR FRK | SOCIAL HUB\n\n"
            "Explore my official digital accounts.\n\n"
            "Select a platform:"
        ),

        "about_text": (
            "ℹ️ ABOUT AMIR FRK\n\n"
            "AMIR FRK is a personal digital identity "
            "representing online presence and activities.\n\n"
            "Technology • AI • Science • Gaming\n\n"
            "DREAM BIG. BUILD BIGGER."
        ),

        "psn_text": (
            "🎮 PLAYSTATION NETWORK\n\n"
            "PSN ID:\n"
            "AMIR_STAR-9030"
        ),

        "language_text": "🌍 Select your language:",

        "help_text": (
            "AMIR FRK HELP\n\n"
            "/start - Main menu\n"
            "/profile - Personal profile\n"
            "/fields - Fields of activity\n"
            "/social - Social media\n"
            "/about - About AMIR FRK\n"
            "/website - Official website\n"
            "/language - Change language\n"
            "/help - Help"
        ),

        "unknown": "This section is unavailable."
    }
}


# ==========================================
# LANGUAGE MANAGEMENT
# ==========================================

def get_lang(user_id):
    return LANG.get(user_id, "fa")


# ==========================================
# WEBSITE KEYBOARD
# ==========================================

def website_keyboard():
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "🌐 Visit AMIR FRK",
                url=WEBSITE_URL
            )
        ]
    ])


# ==========================================
# MAIN KEYBOARD
# ==========================================

def main_keyboard(lang):

    d = DATA[lang]

    return InlineKeyboardMarkup([

        [
            InlineKeyboardButton(
                d["profile"],
                callback_data="profile"
            )
        ],

        [
            InlineKeyboardButton(
                d["fields"],
                callback_data="fields"
            )
        ],

        [
            InlineKeyboardButton(
                d["social"],
                callback_data="social"
            )
        ],

        [
            InlineKeyboardButton(
                d["about"],
                callback_data="about"
            )
        ],

        [
            InlineKeyboardButton(
                d["website"],
                url=WEBSITE_URL
            )
        ],

        [
            InlineKeyboardButton(
                d["language"],
                callback_data="language"
            )
        ]

    ])


# ==========================================
# SOCIAL KEYBOARD
# ==========================================

def social_keyboard(lang):

    return InlineKeyboardMarkup([

        [
            InlineKeyboardButton(
                "✈️ Telegram",
                url="https://t.me/Amir_Farokhi9030"
            )
        ],

        [
            InlineKeyboardButton(
                "▶️ YouTube",
                url="https://www.youtube.com/@Amir.farokhi_gamer"
            )
        ],

        [
            InlineKeyboardButton(
                "🟣 Rubika",
                url="https://rubika.ir/Amir_Farokhi9030"
            )
        ],

        [
            InlineKeyboardButton(
                "🟠 Eitaa",
                url="https://eitaa.com/Amir_Farokhi9030"
            )
        ],

        [
            InlineKeyboardButton(
                "🎮 PlayStation Network",
                callback_data="psn"
            )
        ],

        [
            InlineKeyboardButton(
                DATA[lang]["website"],
                url=WEBSITE_URL
            )
        ],

        [
            InlineKeyboardButton(
                DATA[lang]["home"],
                callback_data="home"
            )
        ]

    ])


# ==========================================
# NAVIGATION
# ==========================================

def navigation_keyboard(lang):

    d = DATA[lang]

    return InlineKeyboardMarkup([

        [
            InlineKeyboardButton(
                d["home"],
                callback_data="home"
            )
        ],

        [
            InlineKeyboardButton(
                d["social"],
                callback_data="social"
            )
        ],

        [
            InlineKeyboardButton(
                d["website"],
                url=WEBSITE_URL
            )
        ]

    ])


# ==========================================
# START COMMAND
# ==========================================

async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    user_id = str(update.effective_user.id)
    lang = get_lang(user_id)

    await update.message.reply_text(
        DATA[lang]["welcome"],
        reply_markup=main_keyboard(lang)
    )


# ==========================================
# WEBSITE COMMAND
# ==========================================

async def website_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    user_id = str(update.effective_user.id)
    lang = get_lang(user_id)

    await update.message.reply_text(
        DATA[lang]["website_text"],
        reply_markup=website_keyboard()
    )


# ==========================================
# PAGE COMMANDS
# ==========================================

async def send_page(update, context, page):

    user_id = str(update.effective_user.id)
    lang = get_lang(user_id)
    d = DATA[lang]

    if page == "social":

        await update.message.reply_text(
            d["social_text"],
            reply_markup=social_keyboard(lang)
        )

        return

    text = d.get(page + "_text")

    if text:

        await update.message.reply_text(
            text,
            reply_markup=navigation_keyboard(lang)
        )


async def profile_command(update, context):
    await send_page(update, context, "profile")


async def fields_command(update, context):
    await send_page(update, context, "fields")


async def social_command(update, context):
    await send_page(update, context, "social")


async def about_command(update, context):
    await send_page(update, context, "about")


async def language_command(update, context):

    user_id = str(update.effective_user.id)
    lang = get_lang(user_id)

    keyboard = InlineKeyboardMarkup([

        [
            InlineKeyboardButton(
                "🇮🇷 فارسی",
                callback_data="set_fa"
            ),

            InlineKeyboardButton(
                "🇬🇧 English",
                callback_data="set_en"
            )
        ],

        [
            InlineKeyboardButton(
                DATA[lang]["home"],
                callback_data="home"
            )
        ]

    ])

    await update.message.reply_text(
        DATA[lang]["language_text"],
        reply_markup=keyboard
    )


# ==========================================
# BUTTON HANDLER
# ==========================================

async def show_page(update, context):

    query = update.callback_query

    await query.answer()

    user_id = str(query.from_user.id)
    lang = get_lang(user_id)
    d = DATA[lang]

    page = query.data

    if page == "home":

        await query.edit_message_text(
            d["welcome"],
            reply_markup=main_keyboard(lang)
        )

        return

    if page == "language":

        keyboard = InlineKeyboardMarkup([

            [
                InlineKeyboardButton(
                    "🇮🇷 فارسی",
                    callback_data="set_fa"
                ),

                InlineKeyboardButton(
                    "🇬🇧 English",
                    callback_data="set_en"
                )
            ],

            [
                InlineKeyboardButton(
                    d["back"],
                    callback_data="home"
                )
            ]

        ])

        await query.edit_message_text(
            d["language_text"],
            reply_markup=keyboard
        )

        return

    if page in ("set_fa", "set_en"):

        LANG[user_id] = page[-2:]
        lang = get_lang(user_id)

        await query.edit_message_text(
            DATA[lang]["welcome"],
            reply_markup=main_keyboard(lang)
        )

        return

    if page == "social":

        await query.edit_message_text(
            d["social_text"],
            reply_markup=social_keyboard(lang)
        )

        return

    if page == "psn":

        await query.edit_message_text(
            d["psn_text"],
            reply_markup=navigation_keyboard(lang)
        )

        return

    text_key = page + "_text"

    if text_key in d:

        await query.edit_message_text(
            d[text_key],
            reply_markup=navigation_keyboard(lang)
        )

        return


# ==========================================
# HELP COMMAND
# ==========================================

async def help_command(update, context):

    lang = get_lang(str(update.effective_user.id))

    await update.message.reply_text(
        DATA[lang]["help_text"]
    )


# ==========================================
# BOT COMMAND MENU
# ==========================================

async def post_init(application):

    await application.bot.set_my_commands([

        BotCommand("start", "Open AMIR FRK"),
        BotCommand("profile", "Personal profile"),
        BotCommand("fields", "Fields of activity"),
        BotCommand("social", "Social media accounts"),
        BotCommand("about", "About AMIR FRK"),
        BotCommand("website", "Official website"),
        BotCommand("language", "Change language"),
        BotCommand("help", "System help")

    ])


# ==========================================
# ERROR HANDLER
# ==========================================

async def error_handler(update, context):

    logger.error(
        "An error occurred while processing an update.",
        exc_info=context.error
    )


# ==========================================
# MAIN
# ==========================================

def main():

    app = (
        Application.builder()
        .token(TOKEN)
        .post_init(post_init)
        .build()
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("profile", profile_command))
    app.add_handler(CommandHandler("fields", fields_command))
    app.add_handler(CommandHandler("social", social_command))
    app.add_handler(CommandHandler("about", about_command))
    app.add_handler(CommandHandler("website", website_command))
    app.add_handler(CommandHandler("language", language_command))
    app.add_handler(CommandHandler("help", help_command))

    app.add_handler(
        CallbackQueryHandler(show_page)
    )

    app.add_error_handler(error_handler)

    logger.info("AMIR FRK DIGITAL IDENTITY STARTED")

    app.run_polling()


if __name__ == "__main__":
    main()
