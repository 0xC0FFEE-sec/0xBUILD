from telegram import ReplyKeyboardMarkup, KeyboardButton

"""
Funzioni Keyboard per Telegram:
- per keyboard si intende i bottoni ossia il fatto che schiacciando i bottoni
invio del testo esattamente quegli dei bottoni
"""

def get_cve_keyboard():
    keyboard = [
        [KeyboardButton("🛡️ Ricerca"), KeyboardButton("🛡️ Journal")],
        [KeyboardButton("⬅️ Indietro")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

def get_main_keyboard():
    keyboard = [
        [KeyboardButton("📊 Status"),KeyboardButton("🐳 Docker"),KeyboardButton("🛡️ CVE")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

def get_status_keyboard():
    keyboard = [
        [KeyboardButton("📊 Risorse"), KeyboardButton("📊 Servizi")],
        [KeyboardButton("📊 Prossimo update"), KeyboardButton("⬅️ Indietro")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

def get_docker_keyboard():
    keyboard = [
        [KeyboardButton("🐳 Container"), KeyboardButton("🐳 Aggiornamenti")],
        [KeyboardButton("⬅️ Indietro")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
