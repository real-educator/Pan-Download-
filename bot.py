
import logging

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

from config import (
    BOT_TOKEN,
    BOT_NAME,
    INCOME_TAX_URL,
    PROTEAN_URL,
    VERIFY_PAN_URL,
)

# Do not log user messages or sensitive information.
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.WARNING,
)

logger = logging.getLogger(__name__)


def main_menu():
    keyboard = [
        [
            InlineKeyboardButton(
                "🔍 PAN STATUS / e-PAN",
                callback_data="status"
            )
        ],
        [
            InlineKeyboardButton(
                "📥 DOWNLOAD e-PAN",
                callback_data="download"
            )
        ],
        [
            InlineKeyboardButton(
                "🆕 APPLY FOR NEW PAN",
                url=INCOME_TAX_URL
            )
        ],
        [
            InlineKeyboardButton(
                "✅ VERIFY PAN",
                url=VERIFY_PAN_URL
            )
        ],
        [
            InlineKeyboardButton(
                "ℹ️ HELP",
                callback_data="help"
            ),
            InlineKeyboardButton(
                "🔐 PRIVACY",
                callback_data="privacy"
            )
        ],
    ]

    return InlineKeyboardMarkup(keyboard)


async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    user = update.effective_user

    welcome = (
        f"👋 Welcome to {BOT_NAME}!\n\n"
        "Your PAN assistance service.\n\n"
        "Choose an option below:\n\n"
        "🔍 Check your e-PAN status\n"
        "📥 Access official e-PAN download\n"
        "🆕 Apply for a new e-PAN\n"
        "✅ Verify PAN through official services\n\n"
        "⚠️ Never send Aadhaar numbers, PAN numbers "
        "or OTPs in this Telegram chat."
    )

    await update.message.reply_text(
        welcome,
        reply_markup=main_menu()
    )


async def button_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    query = update.callback_query

    await query.answer()

    if query.data == "status":

        text = (
            "🔍 PAN STATUS CHECK\n\n"
            "You can check your e-PAN application "
            "status using the official Income Tax portal.\n\n"
            "Steps:\n"
            "1. Open the official portal.\n"
            "2. Select Instant e-PAN.\n"
            "3. Select Check Status / Download PAN.\n"
            "4. Complete Aadhaar OTP verification "
            "directly on the government website.\n"
            "5. View your application status.\n\n"
            "Never share your OTP with this bot."
        )

        keyboard = [
            [
                InlineKeyboardButton(
                    "🌐 OPEN OFFICIAL PORTAL",
                    url=INCOME_TAX_URL
                )
            ],
            [
                InlineKeyboardButton(
                    "⬅️ BACK TO MENU",
                    callback_data="home"
                )
            ]
        ]

    elif query.data == "download":

        text = (
            "📥 OFFICIAL e-PAN DOWNLOAD\n\n"
            "If your e-PAN has already been allotted, "
            "you can download it from the authorized "
            "service that processed your application.\n\n"
            "For Instant e-PAN applications:\n"
            "1. Open Income Tax e-Filing.\n"
            "2. Select Instant e-PAN.\n"
            "3. Choose Check Status / Download PAN.\n"
            "4. Complete OTP verification on the portal.\n"
            "5. If allotted, select Download e-PAN.\n\n"
            "For applications processed through Protean, "
            "use its official download facility.\n\n"
            "The bot does not retrieve or store your PAN PDF."
        )

        keyboard = [
            [
                InlineKeyboardButton(
                    "🏛 INCOME TAX DOWNLOAD",
                    url=INCOME_TAX_URL
                )
            ],
            [
                InlineKeyboardButton(
                    "📄 PROTEAN DOWNLOAD",
                    url=PROTEAN_URL
                )
            ],
            [
                InlineKeyboardButton(
                    "⬅️ BACK TO MENU",
                    callback_data="home"
                )
            ]
        ]

    elif query.data == "help":

        text = (
            "ℹ️ HOW TO USE THIS BOT\n\n"
            "/start - Open main menu\n"
            "/help - Get help\n"
            "/privacy - Privacy information\n\n"
            "This bot provides links and guidance "
            "for official PAN services.\n\n"
            "It does not search private PAN databases "
            "or collect Aadhaar OTPs."
        )

        keyboard = [
            [
                InlineKeyboardButton(
                    "⬅️ BACK TO MENU",
                    callback_data="home"
                )
            ]
        ]

    elif query.data == "privacy":

        text = (
            "🔐 PRIVACY & SECURITY\n\n"
            "1. Do not send Aadhaar or PAN numbers "
            "in this chat.\n"
            "2. Never share OTPs or passwords.\n"
            "3. Complete verification only on official "
            "government websites.\n"
            "4. This bot does not save identity documents.\n"
            "5. Do not use this bot to retrieve another "
            "person's PAN details.\n\n"
            "Your identity verification stays with "
            "the authorized service."
        )

        keyboard = [
            [
                InlineKeyboardButton(
                    "⬅️ BACK TO MENU",
                    callback_data="home"
                )
            ]
        ]

    elif query.data == "home":

        await query.edit_message_text(
            f"👋 Welcome to {BOT_NAME}!\n\n"
            "Select a PAN service:",
            reply_markup=main_menu()
        )
        return

    else:
        return

    await query.edit_message_text(
        text,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def help_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.message.reply_text(
        "Use /start to open the PAN assistance menu."
    )


async def privacy_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.message.reply_text(
        "🔐 Never send Aadhaar, PAN numbers, OTPs "
        "or passwords in this chat.\n\n"
        "Complete identity verification directly "
        "on official websites."
    )


async def text_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.message.reply_text(
        "Please use the buttons in /start.\n\n"
        "For your security, do not send Aadhaar "
        "numbers, PAN details or OTPs here."
    )


def run_bot():

    if not BOT_TOKEN:
        raise ValueError(
            "BOT_TOKEN missing. Add it to your .env file."
        )

    app = (
        Application.builder()
        .token(BOT_TOKEN)
        .build()
    )

    app.add_handler(
        CommandHandler("start", start)
    )

    app.add_handler(
        CommandHandler("help", help_command)
    )

    app.add_handler(
        CommandHandler("privacy", privacy_command)
    )

    app.add_handler(
        CallbackQueryHandler(button_handler)
    )

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            text_handler
        )
    )

    print(f"{BOT_NAME} is running!")

    app.run_polling(
        allowed_updates=Update.ALL_TYPES
    )


if __name__ == "__main__":
    run_bot()
          
