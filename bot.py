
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

# =====================================
# AMIR STAR INFORMATION SYSTEM
# Version 1.0
# =====================================

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN environment variable is missing.")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

LANG = {}

DATA = {
    "fa": {
        "welcome": (
            "🚀 به سیستم اطلاعاتی AMIR STAR خوش آمدید.\n\n"
            "یک مرکز اطلاعاتی دیجیتال برای معرفی هویت، "
            "پروژه‌ها و حوزه‌های فعالیت امیر.\n\n"
            "یک بخش را انتخاب کنید:"
        ),
        "profile": "👤 پروفایل شخصی",
        "projects": "🚀 پروژه‌ها",
        "fields": "🌐 حوزه‌های فعالیت",
        "skills": "💻 مهارت‌های فنی",
        "vision": "🎯 چشم‌انداز",
        "studio": "🏢 استودیو",
        "about": "ℹ️ درباره من",
        "language": "🌍 تغییر زبان",
        "home": "🏠 صفحه اصلی",
        "back": "⬅️ بازگشت",
        "profile_text": (
            "👤 پروفایل AMIR STAR\n\n"
            "نام: امیر\n"
            "شناسه دیجیتال: AMIR STAR\n"
            "وضعیت: دانش‌آموز\n\n"
            "فعال حوزه فناوری، بازی‌سازی و علوم."
        ),
        "projects_text": (
            "🚀 پروژه‌های AMIR STAR\n\n"
            "🎮 Hawkins Shadows\n"
            "توسعه یک بازی جهان‌باز.\n\n"
            "🤖 Amir E.V.\n"
            "پروژه دستیار هوش مصنوعی شخصی.\n\n"
            "📊 NEXUS Performance Analytics\n"
            "سامانه تحلیل عملکرد آزمون‌ها.\n\n"
            "🏢 AMR VISION Studios\n"
            "هویت استودیویی و توسعه پروژه‌های خلاقانه."
        ),
        "fields_text": (
            "🌐 حوزه‌های فعالیت\n\n"
            "🎮 Game Development\n"
            "💻 Technology & Computer Science\n"
            "🤖 Artificial Intelligence\n"
            "🧮 Physics & Mathematics\n"
            "🚀 Space Science & Astronomy\n"
            "🌌 Virtual World Design"
        ),
        "skills_text": (
            "💻 مهارت‌های فنی\n\n"
            "• AutoCAD 2D Architecture\n"
            "• Unreal Engine\n"
            "• Python\n"
            "• Computer Technology\n\n"
            "این فهرست قابل توسعه است."
        ),
        "vision_text": (
            "🎯 چشم‌انداز AMIR STAR\n\n"
            "توسعه فناوری، خلق جهان‌های مجازی "
            "و مشارکت در آینده علوم و مهندسی.\n\n"
            "DREAM BIG. BUILD BIGGER."
        ),
        "studio_text": (
            "🏢 AMR VISION STUDIOS\n\n"
            "هویت استودیویی برای توسعه پروژه‌های "
            "نرم‌افزاری، بازی‌سازی و فناوری."
        ),
        "about_text": (
            "ℹ️ درباره AMIR STAR\n\n"
            "AMIR STAR یک هویت دیجیتال شخصی "
            "با تمرکز بر توسعه پروژه‌ها، فناوری "
            "و علوم است.\n\n"
            "Powered by AMR VISION."
        ),
        "language_text": "زبان موردنظر را انتخاب کنید:"
    },

    "en": {
        "welcome": (
            "🚀 Welcome to AMIR STAR INFORMATION SYSTEM.\n\n"
            "Your digital gateway to personal identity, "
            "projects and fields of activity.\n\n"
            "Select a section:"
        ),
        "profile": "👤 Personal Profile",
        "projects": "🚀 Projects",
        "fields": "🌐 Fields of Activity",
        "skills": "💻 Technical Skills",
        "vision": "🎯 Vision",
        "studio": "🏢 Studio",
        "about": "ℹ️ About",
        "language": "🌍 Change Language",
        "home": "🏠 Main Menu",
        "back": "⬅️ Back",
        "profile_text": (
            "👤 AMIR STAR PROFILE\n\n"
            "Name: Amir\n"
            "Digital Identity: AMIR STAR\n"
            "Status: Student\n\n"
            "Active in technology, game development and science."
        ),
        "projects_text": (
            "🚀 AMIR STAR PROJECTS\n\n"
            "🎮 Hawkins Shadows\n"
            "Open-world game development.\n\n"
            "🤖 Amir E.V.\n"
            "Personal AI assistant project.\n\n"
            "📊 NEXUS Performance Analytics\n"
            "Exam performance analytics system.\n\n"
            "🏢 AMR VISION Studios\n"
            "Creative and development studio identity."
        ),
        "fields_text": (
            "🌐 FIELDS OF ACTIVITY\n\n"
            "🎮 Game Development\n"
            "💻 Technology & Computer Science\n"
            "🤖 Artificial Intelligence\n"
            "🧮 Physics & Mathematics\n"
            "🚀 Space Science & Astronomy\n"
            "🌌 Virtual World Design"
        ),
        "skills_text": (
            "💻 TECHNICAL SKILLS\n\n"
            "• AutoCAD 2D Architecture\n"
            "• Unreal Engine\n"
            "• Python\n"
            "• Computer Technology\n\n"
            "This list can be expanded."
        ),
        "vision_text": (
            "🎯 AMIR STAR VISION\n\n"
            "Developing technology, creating virtual worlds "
            "and contributing to science and engineering.\n\n"
            "DREAM BIG. BUILD BIGGER."
        ),
        "studio_text": (
            "🏢 AMR VISION STUDIOS\n\n"
            "A studio identity for software development, "
            "game development and technology projects."
        ),
        "about_text": (
            "ℹ️ ABOUT AMIR STAR\n\n"
            "AMIR STAR is a personal digital identity "
            "focused on projects, technology and science.\n\n"
            "Powered by AMR VISION."
        ),
        "language_text": "Select your language:"
    }
}


def get_lang(user_id):
    return LANG.get(user_id, "fa")


def main_keyboard(lang):
    d = DATA[lang]

    buttons = [
        [
            InlineKeyboardButton(d["profile"], callback_data="profile"),
            InlineKeyboardButton(d["projects"], callback_data="projects")
        ],
        [
            InlineKeyboardButton(d["fields"], callback_data="fields"),
            InlineKeyboardButton(d["skills"], callback_data="skills")
        ],
        [
            InlineKeyboardButton(d["vision"], callback_data="vision"),
            InlineKeyboardButton(d["studio"], callback_data="studio")
        ],
        [
            InlineKeyboardButton(d["about"], callback_data="about")
        ],
        [
            InlineKeyboardButton(d["language"], callback_data="language")
        ]
    ]

    return InlineKeyboardMarkup(buttons)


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
                d["language"],
                callback_data="language"
            )
        ]
    ])


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    lang = get_lang(user_id)
    d = DATA[lang]

    await update.message.reply_text(
        d["welcome"],
        reply_markup=main_keyboard(lang)
    )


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
                InlineKeyboardButton("🇮🇷 فارسی", callback_data="set_fa"),
                InlineKeyboardButton("🇬🇧 English", callback_data="set_en")
            ],
            [
                InlineKeyboardButton(d["back"], callback_data="home")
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
        d = DATA[lang]

        await query.edit_message_text(
            d["welcome"],
            reply_markup=main_keyboard(lang)
        )
        return

    text_key = page + "_text"

    if text_key in d:
        await query.edit_message_text(
            d[text_key],
            reply_markup=navigation_keyboard(lang)
        )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = get_lang(str(update.effective_user.id))

    text = (
        "از دکمه‌های منوی اصلی استفاده کنید."
        if lang == "fa"
        else "Use the buttons in the main menu."
    )

    await update.message.reply_text(text)


async def post_init(application):
    await application.bot.set_my_commands([
        BotCommand("start", "Launch AMIR STAR system"),
        BotCommand("profile", "Personal profile"),
        BotCommand("projects", "My projects"),
        BotCommand("help", "System help")
    ])


def main():
    app = (
        Application.builder()
        .token(TOKEN)
        .post_init(post_init)
        .build()
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(show_page))

    logger.info("AMIR STAR SYSTEM STARTED")

    app.run_polling()


if __name__ == "__main__":
    main()
