<<<<<<< HEAD
import logging
import os
from datetime import datetime, timedelta, time
from zoneinfo import ZoneInfo

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler, ContextTypes
)

# ---------- Setup ----------
logging.basicConfig(level=logging.INFO)
BOOKINGS = {}
BOOKING_COUNTER = 1  # Start booking IDs from B-1
TIMEZONE = ZoneInfo("Africa/Cairo")


# ---------- Start ----------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💈 Welcome to BarberPro!\n\nPlease choose a service to book:",
        reply_markup=service_menu()
    )


def service_menu():
    keyboard = [
        [InlineKeyboardButton("💇‍♂️ Haircut", callback_data="service_Haircut")],
        [InlineKeyboardButton("🧔 Beard", callback_data="service_Beard")],
        [InlineKeyboardButton("💆 Skincare", callback_data="service_Skincare")],
        [InlineKeyboardButton("💇‍♂️ Haircut + Beard", callback_data="service_Haircut+Beard")],
        [InlineKeyboardButton("💇‍♂️ All Services", callback_data="service_All")],
    ]
    return InlineKeyboardMarkup(keyboard)


# ---------- Callback Handler ----------
async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    data = query.data
    await query.answer()

    if data.startswith("service_"):
        service = data.replace("service_", "")
        context.user_data["service"] = service
        await show_dates(query)

    elif data.startswith("date_"):
        date = data.replace("date_", "")
        context.user_data["date"] = date
        await show_times(query, date)

    elif data.startswith("time_"):
        _, date, slot = data.split("_", 2)
        context.user_data["time"] = slot
        await confirm_booking(query, context)


# ---------- Date Selection ----------
async def show_dates(query):
    today = datetime.now(TIMEZONE).date()
    buttons = []

    for i in range(3):  # today + next 2 days
        day = today + timedelta(days=i)
        buttons.append([
            InlineKeyboardButton(day.strftime("%Y-%m-%d - %A, %b %d"), callback_data=f"date_{day}")
        ])

    await query.edit_message_text(
        "📅 Please choose a date:",
        reply_markup=InlineKeyboardMarkup(buttons)
    )


# ---------- Time Slots ----------
def generate_time_slots(date_str):
    now = datetime.now(TIMEZONE)
    date_obj = datetime.strptime(date_str, "%Y-%m-%d").date()
    slots = []

    for hour in range(9, 23):  # 9 AM → 11 PM
        start = time(hour, 0)
        end = time(hour + 1, 0)
        start_dt = datetime.combine(date_obj, start, tzinfo=TIMEZONE)

        # Skip past hours for today
        if date_obj == now.date() and start_dt <= now:
            continue

        slot_text = f"{start.strftime('%I:%M %p')} - {end.strftime('%I:%M %p')}"
        slots.append(slot_text)

    return slots


async def show_times(query, date):
    all_slots = generate_time_slots(date)
    booked = BOOKINGS.get(date, [])
    available = [s for s in all_slots if s not in booked]

    if not available:
        await query.edit_message_text("❌ No available time slots for this date.")
        return

    buttons = [
        [InlineKeyboardButton(slot, callback_data=f"time_{date}_{slot}")]
        for slot in available
    ]

    await query.edit_message_text(
        f"⏰ Choose a time for {datetime.strptime(date, '%Y-%m-%d').strftime('%A, %b %d')}:",
        reply_markup=InlineKeyboardMarkup(buttons)
    )


# ---------- Confirmation ----------
async def confirm_booking(query, context):
    global BOOKING_COUNTER

    service = context.user_data["service"]
    date = context.user_data["date"]
    slot = context.user_data["time"]

    BOOKINGS.setdefault(date, []).append(slot)

    booking_id = f"B-{BOOKING_COUNTER}"
    BOOKING_COUNTER += 1

    await query.edit_message_text(
        f"✅ *Booking Confirmed!*\n\n"
        f"🆔 Booking ID: *{booking_id}*\n"
        f"💇 Service: {service}\n"
        f"📅 Date: {datetime.strptime(date, '%Y-%m-%d').strftime('%A, %b %d')}\n"
        f"⏰ Time: {slot}\n\n"
        f"Thank you for booking with BarberPro! 💈",
        parse_mode="Markdown"
    )


# ---------- Main ----------
def main():
    TOKEN = os.getenv("BOT_TOKEN")  # <-- ENVIRONMENT VARIABLE

    if not TOKEN:
        raise ValueError("❌ ERROR: BOT_TOKEN is not set in environment variables.")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(handle_callback))

    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
=======
import logging
import os
from datetime import datetime, timedelta, time
from zoneinfo import ZoneInfo

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler, ContextTypes
)

# ---------- Setup ----------
logging.basicConfig(level=logging.INFO)
BOOKINGS = {}
BOOKING_COUNTER = 1  # Start booking IDs from B-1
TIMEZONE = ZoneInfo("Africa/Cairo")


# ---------- Start ----------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💈 Welcome to BarberPro!\n\nPlease choose a service to book:",
        reply_markup=service_menu()
    )


def service_menu():
    keyboard = [
        [InlineKeyboardButton("💇‍♂️ Haircut", callback_data="service_Haircut")],
        [InlineKeyboardButton("🧔 Beard", callback_data="service_Beard")],
        [InlineKeyboardButton("💆 Skincare", callback_data="service_Skincare")],
        [InlineKeyboardButton("💇‍♂️ Haircut + Beard", callback_data="service_Haircut+Beard")],
        [InlineKeyboardButton("💇‍♂️ All Services", callback_data="service_All")],
    ]
    return InlineKeyboardMarkup(keyboard)


# ---------- Callback Handler ----------
async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    data = query.data
    await query.answer()

    if data.startswith("service_"):
        service = data.replace("service_", "")
        context.user_data["service"] = service
        await show_dates(query)

    elif data.startswith("date_"):
        date = data.replace("date_", "")
        context.user_data["date"] = date
        await show_times(query, date)

    elif data.startswith("time_"):
        _, date, slot = data.split("_", 2)
        context.user_data["time"] = slot
        await confirm_booking(query, context)


# ---------- Date Selection ----------
async def show_dates(query):
    today = datetime.now(TIMEZONE).date()
    buttons = []

    for i in range(3):  # today + next 2 days
        day = today + timedelta(days=i)
        buttons.append([
            InlineKeyboardButton(day.strftime("%Y-%m-%d - %A, %b %d"), callback_data=f"date_{day}")
        ])

    await query.edit_message_text(
        "📅 Please choose a date:",
        reply_markup=InlineKeyboardMarkup(buttons)
    )


# ---------- Time Slots ----------
def generate_time_slots(date_str):
    now = datetime.now(TIMEZONE)
    date_obj = datetime.strptime(date_str, "%Y-%m-%d").date()
    slots = []

    for hour in range(9, 23):  # 9 AM → 11 PM
        start = time(hour, 0)
        end = time(hour + 1, 0)
        start_dt = datetime.combine(date_obj, start, tzinfo=TIMEZONE)

        # Skip past hours for today
        if date_obj == now.date() and start_dt <= now:
            continue

        slot_text = f"{start.strftime('%I:%M %p')} - {end.strftime('%I:%M %p')}"
        slots.append(slot_text)

    return slots


async def show_times(query, date):
    all_slots = generate_time_slots(date)
    booked = BOOKINGS.get(date, [])
    available = [s for s in all_slots if s not in booked]

    if not available:
        await query.edit_message_text("❌ No available time slots for this date.")
        return

    buttons = [
        [InlineKeyboardButton(slot, callback_data=f"time_{date}_{slot}")]
        for slot in available
    ]

    await query.edit_message_text(
        f"⏰ Choose a time for {datetime.strptime(date, '%Y-%m-%d').strftime('%A, %b %d')}:",
        reply_markup=InlineKeyboardMarkup(buttons)
    )


# ---------- Confirmation ----------
async def confirm_booking(query, context):
    global BOOKING_COUNTER

    service = context.user_data["service"]
    date = context.user_data["date"]
    slot = context.user_data["time"]

    BOOKINGS.setdefault(date, []).append(slot)

    booking_id = f"B-{BOOKING_COUNTER}"
    BOOKING_COUNTER += 1

    await query.edit_message_text(
        f"✅ *Booking Confirmed!*\n\n"
        f"🆔 Booking ID: *{booking_id}*\n"
        f"💇 Service: {service}\n"
        f"📅 Date: {datetime.strptime(date, '%Y-%m-%d').strftime('%A, %b %d')}\n"
        f"⏰ Time: {slot}\n\n"
        f"Thank you for booking with BarberPro! 💈",
        parse_mode="Markdown"
    )


# ---------- Main ----------
def main():
    TOKEN = os.getenv("BOT_TOKEN")  # <-- ENVIRONMENT VARIABLE

    if not TOKEN:
        raise ValueError("❌ ERROR: BOT_TOKEN is not set in environment variables.")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(handle_callback))

    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
>>>>>>> 0a0f5ec446391442c6d810f7e5d89d5df6bd228f
