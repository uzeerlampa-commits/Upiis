# ZRX AI Voice Demo

Educational Hindi voice announcements only. No betting, wagering, colour-trading signals, real-money activity, or claims of predictive accuracy.

## Railway setup

The dashboard runs without Telegram credentials. To enable the optional personal-account voice announcer, add these variables to the Railway service:

- `API_ID`: Telegram API ID from my.telegram.org
- `API_HASH`: Telegram API hash from my.telegram.org
- `SESSION_STRING`: personal-account session string generated locally; treat it like a password
- `CHANNEL_IDS`: comma-separated numeric channel IDs
- `TTS_VOICE`: optional, defaults to `hi-IN-SwaraNeural`

Never paste OTPs, passwords, API hashes, or session strings into ChatGPT or public GitHub. Generate the session locally and add it directly in Railway Variables. Revoke the session from Telegram Devices if it is ever exposed.

The personal account must already be an administrator with permission to speak. A voice chat must be active in each target channel when the scheduled announcement runs. This integration does not create/start a voice chat; it attempts to join an existing one. It announces only a neutral AI-disclosed educational message at 08:00, 11:00, 15:00, 19:00 and 22:00 Asia/Kolkata time, and pauses after five completed announcements.

## Local run

`pip install -r requirements.txt`
`python runner.py`
