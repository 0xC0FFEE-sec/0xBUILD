import os
import logging

from homelab import *
from keyboard import *
from config import TOKEN, ADMIN_ID, SERVERS

from dotenv import load_dotenv
from telegram import  Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters

# ----- FUNZIONI Config -----

load_dotenv()

TOKEN = os.getenv("TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

SERVERS = {
    "server-1": {
        "host": os.getenv("SERVER1_HOST"),
        "user": os.getenv("SERVER1_USER"),
        "password": os.getenv("SERVER1_PASS"),
        "mount": "/mnt/external-disk"
    },
    "server-2": {
        "host": os.getenv("SERVER2_HOST"),
        "user": os.getenv("SERVER2_USER"),
        "password": os.getenv("SERVER2_PASS")
    },
}

# ----- FUNZIONI Utility --------------------------------------------------------------------------------

def is_admin(update: Update) -> bool:
    return update.effective_user.id == ADMIN_ID

async def post_init(application):
    await application.bot.send_message(
        chat_id=ADMIN_ID,
        text="👁️ NullWatch is online.",
        parse_mode="HTML",
        reply_markup=get_main_keyboard()
    )

# ----- FUNZIONI Dati --------------------------------------------------------------------------------
async def handle_buttons(update: Update, context) -> None:
    if not is_admin(update):
        return

    text = update.message.text

    # Menu principale

    if text == "📊 Status":
        await update.message.reply_text(
            "📊 <b>Status</b>\n\n"
            "📊 Risorse → CPU, RAM, disco, uptime dei server\n"
            "📊 Servizi → stato dei servizi attivi\n"
            "📊 Prossimo update → quando è schedulato il prossimo aggiornamento",
            parse_mode="HTML",
            reply_markup=get_status_keyboard()
        )
    elif text == "🐳 Docker":
        await update.message.reply_text(
            "🐳 <b>Docker</b>\n\n"
            "🐳 Container → lista container attivi con versione\n"
            "🐳 Aggiornamenti → controlla se ci sono immagini nuove",
            parse_mode="HTML",
            reply_markup=get_docker_keyboard()
        )
    elif text == "🛡️ CVE":
        await update.message.reply_text(
            "🛡️ <b>CVE</b>\n\n"
            "🛡️ Ricerca → cerca vulnerabilità per servizio\n"
            "🛡️ Journal → ultimi CVE rilevanti per il tuo homelab",
            parse_mode="HTML",
            reply_markup=get_cve_keyboard()
        )
    elif text == "⬅️ Indietro":
        await update.message.reply_text(
            "👁️ <b>NullWatch</b> — Menu principale",
            parse_mode="HTML",
            reply_markup=get_main_keyboard()
        )

    # Sottomenu Status
    elif text == "📊 Risorse":
        await update.message.reply_text(get_all_stats(), parse_mode="HTML")
    elif text == "📊 Servizi":
        await update.message.reply_text(check_services(), parse_mode="HTML")
    elif text == "📊 Prossimo update":
