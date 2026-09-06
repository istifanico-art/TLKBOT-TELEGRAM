# main.py
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
import config

logging.basicConfig(format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("الدخول المجاني", callback_data="free_access")],
        [InlineKeyboardButton("الدفع بالكريبتو", callback_data="crypto_pay")],
        [InlineKeyboardButton("تيليجرام ستارز", callback_data="telegram_stars")],
        [InlineKeyboardButton("🔄 إعادة تشغيل", callback_data="restart")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("مرحباً بك! اختر طريقة الاشتراك المناسبة لك:", reply_markup=reply_markup)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == "free_access":
        await query.message.edit_text(f"شروط الدخول المجاني لقناة {config.CHANNEL_ID} باستخدام الكود الترويجي: {config.PROMO_CODE}.")
    elif query.data == "crypto_pay":
        wallets_text = (
            "للاشتراك عبر العملات الرقمية، يرجى التحويل إلى إحدى العناوين التالية:\n\n"
            f"🔹 **USDT**: `{config.CRYPTO_WALLETS['USDT']}`\n"
            f"🔹 **TRON**: `{config.CRYPTO_WALLETS['TRON']}`\n"
            f"🔹 **BTC**: `{config.CRYPTO_WALLETS['BTC']}`\n\n"
            "بعد التنسيق، أرسل إيصال الدفع للإدارة."
        )
        await query.message.edit_text(wallets_text, parse_mode="Markdown")
    elif query.data == "telegram_stars":
        await query.message.edit_text("للاشتراك الفوري باستخدام نجوم تيليجرام، اضغط على الفاتورة لإتمام الدفع.")
    elif query.data == "restart":
        await start(update, context)

def main():
    app = Application.builder().token(config.TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.run_polling()

if __name__ == "__main__":
    main()