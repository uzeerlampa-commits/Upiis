"""Optional personal-account Telegram voice-chat announcer.

Configure API_ID, API_HASH, SESSION_STRING and CHANNEL_IDS in Railway Variables.
The target channel must already have an active voice chat and the account must
have permission to speak. This sends only a neutral educational notice.
"""
import asyncio
import logging
import os
import tempfile
from pathlib import Path

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from edge_tts import Communicate
from pyrogram import Client
from pytgcalls import PyTgCalls
from pytgcalls.types import MediaStream

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("zrx-voice-demo")

TIMES = [(8, 0), (11, 0), (15, 0), (19, 0), (22, 0)]
ANNOUNCEMENT = (
    "नमस्कार दोस्तों। यह ZRX का एजुकेशनल वॉइस डेमो है। "
    "यह आवाज़ कृत्रिम बुद्धिमत्ता द्वारा बनाई गई है। "
    "आज हम केवल एक सामान्य शैक्षिक घोषणा का परीक्षण कर रहे हैं। "
    "इसमें कोई सट्टेबाज़ी, वास्तविक भविष्यवाणी या जीत का दावा शामिल नहीं है। धन्यवाद।"
)

async def make_audio(path: str):
    voice = os.getenv("TTS_VOICE", "hi-IN-SwaraNeural")
    await Communicate(ANNOUNCEMENT, voice=voice).save(path)

async def run():
    required = ["API_ID", "API_HASH", "SESSION_STRING", "CHANNEL_IDS"]
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        log.warning("Telegram voice scheduler disabled; missing Railway variables: %s", ", ".join(missing))
        return

    try:
        api_id = int(os.environ["API_ID"])
        channel_ids = [int(x.strip()) for x in os.environ["CHANNEL_IDS"].split(",") if x.strip()]
    except ValueError:
        log.exception("API_ID and CHANNEL_IDS must contain numeric IDs")
        return
    if not channel_ids:
        log.error("CHANNEL_IDS is empty")
        return

    client = Client(
        "zrx_voice_demo",
        api_id=api_id,
        api_hash=os.environ["API_HASH"],
        session_string=os.environ["SESSION_STRING"],
        in_memory=True,
    )
    calls = PyTgCalls(client)
    await client.start()
    await calls.start()
    scheduler = AsyncIOScheduler(timezone="Asia/Kolkata")
    state = {"announcements": 0, "closed": False}

    async def announce():
        if state["closed"]:
            return
        # One neutral notice per configured channel; stop after five total notices.
        for chat_id in channel_ids:
            if state["announcements"] >= 5:
                break
            temp = tempfile.NamedTemporaryFile(suffix=".mp3", delete=False)
            temp.close()
            try:
                await make_audio(temp.name)
                await calls.join_group_call(chat_id, MediaStream(temp.name))
                await asyncio.sleep(22)
                await calls.leave_group_call(chat_id)
                state["announcements"] += 1
                log.info("Educational announcement completed (%s/5)", state["announcements"])
            except Exception:
                log.exception("Could not announce in chat %s. Ensure its voice chat is active and account can speak.", chat_id)
            finally:
                Path(temp.name).unlink(missing_ok=True)
        if state["announcements"] >= 5:
            state["closed"] = True
            scheduler.pause()
            log.info("Five demo announcements completed; scheduler paused.")

    for hour, minute in TIMES:
        scheduler.add_job(announce, CronTrigger(hour=hour, minute=minute, timezone="Asia/Kolkata"))
    scheduler.start()
    log.info("Personal Telegram educational voice scheduler started (Asia/Kolkata).")
    try:
        while True:
            await asyncio.sleep(3600)
    finally:
        scheduler.shutdown(wait=False)
        await calls.stop()
        await client.stop()

def start_background():
    asyncio.run(run())
