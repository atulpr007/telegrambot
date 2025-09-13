from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

OLD_USERNAME = "@MovSerColX"
NEW_USERNAME = "@Ott_Wolverine"

async def handle_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message
    caption = msg.caption

    # Agar video/document aur caption me OLD_USERNAME ho
    if (msg.video or msg.document) and caption and OLD_USERNAME in caption:
        # Sirf username replace karo
        replaced_caption = caption.replace(OLD_USERNAME, NEW_USERNAME)
        # Bold banane ke liye HTML tags use karo
        bold_caption = f"<b>{replaced_caption}</b>"

        # Send same video with updated caption
        await context.bot.send_video(
            chat_id=msg.chat.id,
            video=msg.video.file_id if msg.video else msg.document.file_id,
            caption=bold_caption,
            parse_mode='HTML'
        )

if __name__ == '__main__':
    # Yahan apna bot token paste karo
    app = ApplicationBuilder().token("7419240131:AAGkr3r79fVolbYOvxH9VgY9IJ2oIMeQGjE").build()

    # Video handler
    video_handler = MessageHandler(filters.VIDEO | filters.Document.VIDEO, handle_video)
    app.add_handler(video_handler)

    print("🤖 Bot is running... waiting for video...")
    app.run_polling()
