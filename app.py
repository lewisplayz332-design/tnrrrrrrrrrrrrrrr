# language: Python, file: app.py, runtime: Python 3.10+
import os
import sys
import threading
import time
import requests
import re
import subprocess
from flask import Flask, request, jsonify

app = Flask(__name__)

BOT_SCRIPT = '''
import asyncio
import random
import time
import traceback
from datetime import datetime
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
from telegram.error import RetryAfter, Forbidden

BOT_TOKENS = __TOKENS_LIST__
LOOP_DELAY = 0.0
OWNER_ID = __OWNER_ID__
sudo_users = set()

running_loops = {}
prefixes = {}
stats = {"total_changes": 0}
last_change_time = 0
START_TIME = time.time()

# EXTREME RENAME CYCLE
RENAME_MIN = 0.0
RENAME_MAX = 0.25

NC1_TEMPLATES = [
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <🤍> જ⁀➴🤍જ⁀➴🤍જ⁀➴🤍જ⁀➴🤍જ⁀➴🤍જ⁀➴🤍જ⁀➴🤍જ⁀➴🤍 ",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <❤️> જ⁀➴❤️જ⁀➴❤️જ⁀➴❤️જ⁀➴❤️જ⁀➴❤️જ⁀➴❤️જ⁀➴❤️જ⁀➴❤️",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <> જ⁀➴🧡જ⁀➴🧡જ⁀➴🧡જ⁀➴🧡⁀➴🧡જ⁀➴🧡જ⁀➴🧡જ⁀➴🧡 ",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <💛> જ⁀➴💛જ⁀➴💛જ⁀➴💛જ⁀➴💛જ⁀➴💛જ⁀➴💛જ⁀➴💛જ⁀➴💛 ",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <💚> જ⁀➴💚જ⁀➴💚જ⁀➴💚જ⁀➴💚જ⁀➴💚જ⁀➴💚જ⁀➴💚જ⁀➴💚 ",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <🩵> જ⁀➴🩵જ⁀➴🩵જ⁀➴🩵જ⁀➴🩵જ⁀➴🩵જ⁀➴🩵જ⁀➴🩵જ⁀➴🩵",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <💙> જ⁀➴💙જ⁀➴💙જ⁀➴💙જ⁀➴💙જ⁀➴💙જ⁀➴💙જ⁀➴💙જ⁀➴💙",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <💜> જ⁀➴💜જ⁀➴💜જ⁀➴💜જ⁀➴💜જ⁀➴💜જ⁀➴💜જ⁀➴💜જ⁀➴💜",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <🤎> જ⁀➴🤎જ⁀➴🤎જ⁀➴🤎જ⁀➴🤎જ⁀➴🤎જ⁀➴🤎જ⁀➴🤎જ⁀➴🤎",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <🖤> જ⁀➴🖤જ⁀➴🖤જ⁀➴🖤જ⁀➴🖤જ⁀➴🖤જ⁀➴🖤જ⁀➴🖤જ⁀➴🖤",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <🩶> જ⁀➴🩶જ⁀➴🩶જ⁀➴🩶જ⁀➴🩶જ⁀➴🩶જ⁀➴🩶જ⁀➴🩶જ⁀➴🩶",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <🩷> જ⁀➴🩷જ⁀➴🩷જ⁀➴🩷જ⁀➴🩷જ⁀➴🩷જ⁀➴🩷જ⁀➴🩷જ⁀➴🩷",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <💘> જ⁀➴💘જ⁀➴💘જ⁀➴💘જ⁀➴💘જ⁀➴💘જ⁀➴💘જ⁀➴💘જ⁀➴💘",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <💝> જ⁀➴💝જ⁀➴💝જ⁀➴💝જ⁀➴💝જ⁀➴💝જ⁀➴💝જ⁀➴💝જ⁀➴💝",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <💖> જ⁀➴💖જ⁀➴💖જ⁀➴💖જ⁀➴💖જ⁀➴💖જ⁀➴💖જ⁀➴💖જ⁀➴💖",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <💗> જ⁀➴💗જ⁀➴💗જ⁀➴💗જ⁀➴💗જ⁀➴💗જ⁀➴💗જ⁀➴💗જ⁀➴💗",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <💓> જ⁀➴💓જ⁀➴💓જ⁀➴💓જ⁀➴💓જ⁀➴💓જ⁀➴💓જ⁀➴💓જ⁀➴💓",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <❤️‍🩹> જ⁀➴❤️‍🩹જ⁀➴❤️‍🩹જ⁀➴❤️‍🩹જ⁀➴❤️‍🩹જ⁀➴❤️‍🩹જ⁀➴❤️‍🩹જ⁀➴❤️‍🩹જ⁀➴❤️‍🩹",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <♥️> જ⁀➴♥️જ⁀➴♥️જ⁀➴♥️જ⁀➴♥️જ⁀➴♥️જ⁀➴♥️જ⁀➴♥️જ⁀➴♥️",
    "{target} 𝘾𝙃𝙐𝘿𝘼𝙄 𝘼𝙍𝘾 <❤️‍🔥> જ⁀➴❤️‍🔥જ⁀➴❤️‍🔥જ⁀➴❤️‍🔥જ⁀➴❤️‍🔥જ⁀➴❤️‍🔥જ⁀➴❤️‍🔥જ⁀➴❤️‍🔥જ⁀➴❤️‍🔥"
]

TEMPLATES = {"nc1": NC1_TEMPLATES}
MESSAGES = {"nc1": {"desc": "CHUDAI ARC", "on": "🚀 **NC1 SYSTEM ENGAGED**", "off": "⚡ **NC1 SYSTEM TERMINATED**"}}

def get_prefix(chat_id): return prefixes.get(chat_id, "!")
def is_authorized(user_id, chat_id): return user_id == OWNER_ID or user_id in sudo_users

def get_target(update, args):
    if update.message.reply_to_message: return update.message.reply_to_message.from_user.first_name
    if args: return args
    return update.effective_chat.title

async def flood_safe_set_title(bot, chat_id, title):
    global last_change_time
    now = time.time()
    if LOOP_DELAY > 0 and now - last_change_time < LOOP_DELAY:
        await asyncio.sleep(LOOP_DELAY - (now - last_change_time))
    try:
        await bot.set_chat_title(chat_id=chat_id, title=title[:255])
        stats["total_changes"] += 1
        last_change_time = time.time()
        return True
    except RetryAfter as e:
        await asyncio.sleep(e.retry_after + 1)
        return True
    except Forbidden:
        return False
    except Exception as e:
        print(f"[ERROR] {e}")
        return False

async def run_loop(update, context, cmd_name, target):
    chat_id = update.effective_chat.id
    prefix = get_prefix(chat_id)
    if chat_id not in running_loops: running_loops[chat_id] = {}
    running_loops[chat_id][cmd_name] = True
    await update.message.reply_text(
        f"**⚡ SIREN MODULE ACTIVE ⚡**\\n"
        f"**» Module:** `{MESSAGES[cmd_name]['desc']}`\\n"
        f"**» Target:** `{target}`\\n"
        f"**» Rename Cycle:** `{RENAME_MIN}-{RENAME_MAX}s`\\n"
        f"**» Stop:** `{prefix}stop{cmd_name}`\\n",
        parse_mode="Markdown")
    bot_tasks = [run_single_bot(token, chat_id, cmd_name, target, i) for i, token in enumerate(BOT_TOKENS)]
    await asyncio.gather(*bot_tasks)

async def run_single_bot(token, chat_id, cmd_name, target, bot_index):
    # This loop is intentionally immune to errors.
    # It will ONLY exit when running_loops[chat_id][cmd_name] is False.
    app = None
    bot = None
    while running_loops.get(chat_id, {}).get(cmd_name):
        try:
            if app is None:
                app = Application.builder().token(token).build()
                bot = app.bot
                await app.initialize()
            templates = TEMPLATES[cmd_name]
            new_name = random.choice(templates).format(target=target)[:255]
            await flood_safe_set_title(bot, chat_id, new_name)
            await asyncio.sleep(random.uniform(RENAME_MIN, RENAME_MAX))
        except Exception as e:
            print(f"[BOT {bot_index} RECOVERY] {str(e)[:100]}")
            # try to rebuild client and wait a bit before retrying
            try:
                if app is not None:
                    await app.shutdown()
            except Exception:
                pass
            app = None
            bot = None
            await asyncio.sleep(1.0)
    # clean exit when stopll is called
    try:
        if app is not None:
            await app.shutdown()
    except Exception:
        pass

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text: return
    text = update.message.text.strip()
    chat_id = update.effective_chat.id
    user_id = update.effective_user.id
    prefix = get_prefix(chat_id)

    if not text.startswith(prefix): return

    parts = text[len(prefix):].strip().split(maxsplit=1)
    cmd_text = parts[0]
    args = parts[1] if len(parts) > 1 else ""

    if cmd_text == "ping":
        start = time.time()
        msg = await update.message.reply_text("🏓 PING...")
        end = time.time()
        latency = round((end - start) * 1000)
        await msg.edit_text(f"🏓 PONG\\nBot Latency: {latency}ms\\nStatus: ONLINE")
        return

    if cmd_text == "uptime":
        uptime_seconds = int(time.time() - START_TIME)
        hours, remainder = divmod(uptime_seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        await update.message.reply_text(
            f"⏱ **UPTIME**\\n"
            f"**» Time Online:** `{hours}h {minutes}m {seconds}s`\\n"
            f"**» Started:** `{datetime.fromtimestamp(START_TIME).strftime('%Y-%m-%d %H:%M:%S')}`",
            parse_mode="Markdown"
        )
        return

    # ONLY STOPLL STOPS THE BOTS
    if cmd_text == "stopll":
        if not is_authorized(user_id, chat_id): return
        if chat_id in running_loops: running_loops[chat_id].clear()
        return await update.message.reply_text("🛑 **EMERGENCY SHUTDOWN INITIATED**")

    # old command kept for compat but maps to nothing (per your request)
    if cmd_text == "stopnc1":
        if not is_authorized(user_id, chat_id): return
        if running_loops.get(chat_id, {}).get("nc1"): running_loops[chat_id]["nc1"] = False
        return await update.message.reply_text("⚡ **NC1 SYSTEM TERMINATED**")

    if cmd_text.startswith("nc1"):
        if not is_authorized(user_id, chat_id): return
        target = get_target(update, args)
        if not target: return
        if running_loops.get(chat_id, {}).get("nc1"): return
        asyncio.create_task(run_loop(update, context, "nc1", target))
        return

async def main():
    print("[SYSTEM] DEPLOYING SIREN UNITS...")
    for i, token in enumerate(BOT_TOKENS):
        try:
            app = Application.builder().token(token).build()
            app.add_handler(MessageHandler(filters.TEXT, handle_message))
            await app.initialize()
            await app.start()
            await app.updater.start_polling(allowed_updates=Update.ALL_TYPES)
            print(f"[UNIT {i+1}] ONLINE")
        except Exception as e:
            print(f"[UNIT {i+1} FAILED] {e}")
    print("[SYSTEM] ALL UNITS ONLINE. WAITING FOR COMMANDS...")
    await asyncio.Event().wait()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"[FATAL] {e}")
        traceback.print_exc()
'''

LOGS = []
BOT_THREAD = None
TOKENS = {}

def log_msg(msg):
    timestamp = time.strftime("%H:%M:%S")
    LOGS.append(f"[{timestamp}] {msg}")
    if len(LOGS) > 500:
        LOGS.pop(0)

    match = re.search(r"\[UNIT (\d+)\] ONLINE", msg)
    if match:
        unit_num = match.group(1)
        token_name = f"Token {unit_num}"
        if token_name not in TOKENS:
            TOKENS[token_name] = {"start_time": int(time.time())}

def keep_alive():
    url = os.environ.get("RENDER_EXTERNAL_URL")
    if not url: return
    while True:
        time.sleep(300)
        try:
            requests.get(url, timeout=15)
        except Exception:
            pass

if not any(t.name == "KeepAlive" for t in threading.enumerate()):
    threading.Thread(target=keep_alive, name="KeepAlive", daemon=True).start()

def run_bot(single_token, multi_tokens, owner_id):
    global BOT_THREAD, TOKENS
    TOKENS.clear()

    token_list = []
    if single_token:
        token_list.append(single_token)
    if multi_tokens:
        tokens = re.split(r'[,\n]+', multi_tokens)
        for t in tokens:
            t = t.strip()
            if t:
                token_list.append(t)

    if not token_list:
        log_msg("❌ No valid tokens provided.")
        return

    tokens_str = str(token_list)
    script_code = BOT_SCRIPT.replace("__TOKENS_LIST__", tokens_str).replace("__OWNER_ID__", owner_id)

    filepath = os.path.join(os.getcwd(), "telegram_bot.py")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(script_code)

    log_msg(f"📦 Bot script written with {len(token_list)} token(s). Launching...")

    process = subprocess.Popen(
        [sys.executable, "-u", filepath],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    )

    for line in iter(process.stdout.readline, ''):
        log_msg(line.strip())
        if process.poll() is not None:
            break

    process.wait()
    log_msg(f"🛑 Bot exited with code {process.returncode}")

@app.route('/')
def home():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.route('/api/start', methods=['POST'])
def api_start():
    global BOT_THREAD
    if BOT_THREAD is not None and BOT_THREAD.is_alive():
        return jsonify({"error": "Bot is already running."}), 400

    data = request.json
    token = data.get("token", "").strip()
    multi_tokens = data.get("multi_tokens", "").strip()
    owner_id = data.get("owner_id", "").strip()

    if not token and not multi_tokens:
        return jsonify({"error": "Missing token"}), 400
    if not owner_id:
        return jsonify({"error": "Missing owner ID"}), 400

    LOGS.clear()
    log_msg("🔄 Preparing environment...")
    BOT_THREAD = threading.Thread(target=run_bot, args=(token, multi_tokens, owner_id), daemon=True)
    BOT_THREAD.start()

    return jsonify({"status": "ok"})

@app.route('/api/stop', methods=['POST'])
def api_stop():
    global BOT_THREAD
    os.system("pkill -f telegram_bot.py")
    log_msg("⛔ Process terminated manually.")
    BOT_THREAD = None
    TOKENS.clear()
    return jsonify({"status": "ok"})

@app.route('/api/logs')
def api_logs():
    return jsonify({"logs": LOGS, "tokens": TOKENS})

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)