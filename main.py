#!/usr/bin/env python3
# ==================================================
#    💀 CYBER MAINFRAME - FORCE JOIN SYSTEM 💀
#    ⚡ NEXT LVL HACKER THEME ⚡
#    🛡️ BY: Phantom tech
# ==================================================

import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import time
import os

# =============== TERMINAL COLORS ===============
GREEN = '\033[92m'
RED = '\033[91m'
CYAN = '\033[96m'
YELLOW = '\033[93m'
RESET = '\033[0m'
BOLD = '\033[1m'

# =============== BOT CONFIG ===============
# 👈 Apna Bot Token yahan daalo
BOT_TOKEN = "8505053128:AAFpUeuTxju0kHqupiIXvPmvaoA9xnoN1VM" 

# 👈 Apne Channel ka Username (with @) aur Link yahan daalo
CHANNEL_ID = "@ShahgOtp"  
CHANNEL_LINK = "https://t.me/ShahgOtp"

DIVIDER = "✦ ━━━━━━━━━━━━━━━━━━━━ ✦"

bot = telebot.TeleBot(BOT_TOKEN)

def print_banner():
    os.system('clear' if os.name == 'posix' else 'cls')
    print(f"{CYAN}{BOLD}{'='*50}{RESET}")
    print(f"{GREEN}{BOLD}    💀 CYBER MAINFRAME INITIATED 💀{RESET}")
    print(f"{RED}{BOLD}    🚨 FORCE JOIN GATEWAY ACTIVE 🚨{RESET}")
    print(f"{CYAN}{BOLD}{'='*50}{RESET}")
    print(f"{YELLOW}📡 Target Channel: {CHANNEL_ID}{RESET}")
    print(f"{GREEN}✅ Bot is listening for incoming connections...{RESET}\n")

# =============== FORCE JOIN LOGIC ===============
def is_user_subscribed(user_id):
    """Check if user is in the channel"""
    try:
        status = bot.get_chat_member(CHANNEL_ID, user_id).status
        if status in ['left', 'kicked']:
            return False
        return True
    except Exception as e:
        # Agar bot channel mein admin nahi hai toh error aayega
        print(f"{RED}[ERROR] API Check Failed: {e}{RESET}")
        return False

def force_join_markup():
    """Generate Hacker Theme Inline Buttons"""
    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(InlineKeyboardButton("💀 INFILTRATE NETWORK (JOIN)", url=CHANNEL_LINK))
    markup.add(InlineKeyboardButton("⚡ VERIFY CONNECTION", callback_data="verify_access"))
    return markup

# =============== MESSAGE HANDLERS ===============
@bot.message_handler(commands=['start'])
def start_command(message):
    user_id = message.from_user.id
    first_name = message.from_user.first_name

    print(f"{CYAN}[LOG] Connection attempt by ID: {user_id}{RESET}")

    if not is_user_subscribed(user_id):
        # ❌ ACCESS DENIED MESSAGE
        text = f"""
🚨 *SYSTEM BREACH DETECTED* 🚨
{DIVIDER}
❌ *ACCESS DENIED!* `Unidentified user attempting to access the mainframe. Protocol 404 engaged.`

🛡️ You must join our encrypted network to bypass this firewall.
{DIVIDER}
"""
        bot.send_message(user_id, text, parse_mode="Markdown", reply_markup=force_join_markup())
        print(f"{RED}[BLOCKED] Access Denied for ID: {user_id}{RESET}")
    else:
        # ✅ ACCESS GRANTED MESSAGE
        text = f"""
✅ *ACCESS GRANTED* ✅
{DIVIDER}
Welcome to the Mainframe, `{first_name}`.

📡 *Status:* Connected
🛡️ *Security:* Encrypted
⚡ *Privilege:* Admin Level 1

`Waiting for command execution...`
{DIVIDER}
"""
        bot.send_message(user_id, text, parse_mode="Markdown")
        print(f"{GREEN}[GRANTED] Access Approved for ID: {user_id}{RESET}")

@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    """Intercept all other messages if not joined"""
    user_id = message.from_user.id
    
    if not is_user_subscribed(user_id):
        bot.reply_to(message, "⚠️ *ERROR:* You cannot send messages until you bypass the firewall. Send /start", parse_mode="Markdown")
        bot.delete_message(message.chat.id, message.message_id)
    else:
        # Agar join hai toh yahan apni aage ki bot logic daal sakte ho
        bot.reply_to(message, f"💻 *Command Received:* `{message.text}`\n_Executing..._", parse_mode="Markdown")

# =============== CALLBACK HANDLER ===============
@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    user_id = call.from_user.id
    
    if call.data == "verify_access":
        if not is_user_subscribed(user_id):
            bot.answer_callback_query(call.id, "❌ FIREWALL ACTIVE: You have not joined the network yet!", show_alert=True)
        else:
            bot.delete_message(call.message.chat.id, call.message.message_id)
            
            text = f"""
✅ *FIREWALL BYPASSED* ✅
{DIVIDER}
Welcome to the Mainframe, `{call.from_user.first_name}`.

📡 *Status:* Connected
🛡️ *Security:* Encrypted
⚡ *Privilege:* Admin Level 1

`Waiting for command execution...`
{DIVIDER}
"""
            bot.send_message(user_id, text, parse_mode="Markdown")

# =============== START BOT ===============
if __name__ == "__main__":
    print_banner()
    try:
        bot.infinity_polling(timeout=60, long_polling_timeout=60)
    except Exception as e:
        print(f"{RED}CRITICAL ERROR: {e}{RESET}")
