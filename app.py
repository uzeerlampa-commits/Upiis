from flask import Flask, jsonify, render_template_string
from datetime import datetime
from zoneinfo import ZoneInfo
import random

app = Flask(__name__)
IST = ZoneInfo("Asia/Kolkata")
HTML = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ZRX AI Demo</title><style>
*{box-sizing:border-box}body{margin:0;background:#090d18;color:#eaf0ff;font:15px Arial,sans-serif}.wrap{max-width:900px;margin:35px auto;padding:20px}.panel{background:#131b2c;border:1px solid #263550;border-radius:16px;padding:22px;margin:14px 0}.muted{color:#9eacc5}.big{font-size:32px;font-weight:700;margin:12px 0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}.stat{background:#0c1424;padding:16px;border-radius:12px}.button{background:#4f7cff;color:white;border:0;border-radius:10px;padding:12px 18px;font-weight:bold;font-size:15px}.warn{color:#ffcf70}.schedule{line-height:2}footer{color:#8d9bb4;font-size:12px;margin:20px 0}
</style></head><body><main class="wrap"><h1>ZRX AI Voice Demo</h1><p class="muted">Educational simulation only · no betting · no real-money activity</p><section class="panel"><div class="muted">Latest simulated signal</div><div id="signal" class="big">--</div><div id="period" class="muted">Press Generate Demo</div><p><button class="button" onclick="generate()">Generate demo signal</button> <button class="button" onclick="speak()">Play Hindi AI voice</button></p><p id="spoken" class="muted">Voice playback uses your browser's available text-to-speech voice.</p></section><section class="panel"><h2>Session</h2><div class="grid"><div class="stat"><div class="muted">Demo announcements</div><div id="count" class="big">0 / 5</div></div><div class="stat"><div class="muted">Session status</div><div id="status" class="big">Ready</div></div></div><p class="warn">Auto-close after 5 generated demo announcements. These are not wins or predictions for wagering.</p></section><section class="panel"><h2>IST Schedule</h2><div class="schedule">08:00 · 11:00 · 15:00 · 19:00 · 22:00</div><p class="muted">Schedule is displayed for demonstration; automatic Telegram Voice Chat joining/streaming is not connected.</p></section><section class="panel"><h2>Cost tracker</h2><div class="grid"><div class="stat">API cost<br><b>₹0.00</b></div><div class="stat">Voice STT<br><b>₹0.00</b></div><div class="stat">Voice TTS<br><b>₹0.00</b></div><div class="stat">VPS<br><b>Not connected</b></div><div class="stat">Data training<br><b>₹0.00</b></div><div class="stat">Total<br><b>₹0.00*</b></div></div><p class="muted">*Demo placeholders, not measured billing data.</p></section><footer>AI-generated voice must be identified as AI. This dashboard produces random educational demo labels and has no predictive accuracy.</footer></main><script>
let count=0,last='नमस्कार दोस्तों! यह एक एजुकेशनल डेमो है।';let stopped=false;
function generate(){if(stopped)return;const v=Math.random()<.5?'BIG':'SMALL';const n=Math.floor(Math.random()*10);const period=Date.now().toString().slice(-8);document.getElementById('signal').textContent=v+' · '+n;document.getElementById('period').textContent='Demo period '+period+' · Random simulation';count++;document.getElementById('count').textContent=count+' / 5';last='नमस्कार दोस्तों! यह AI द्वारा बनाया गया एजुकेशनल डेमो है। डेमो पीरियड '+period+' के लिए रैंडम सिग्नल '+v+' और नंबर '+n+' है। यह वास्तविक भविष्यवाणी या बेटिंग सलाह नहीं है।';if(count>=5){stopped=true;document.getElementById('status').textContent='Closed';}}
function speak(){if(!('speechSynthesis'in window)){document.getElementById('spoken').textContent='Text-to-speech is not supported in this browser.';return;}const u=new SpeechSynthesisUtterance(last);u.lang='hi-IN';u.rate=.92;u.pitch=1.05;speechSynthesis.cancel();speechSynthesis.speak(u);document.getElementById('spoken').textContent='Playing AI-generated Hindi voice.';}
</script></body></html>"""
@app.get("/")
def home():
    return render_template_string(HTML)
@app.get("/health")
def health():
    return jsonify(status="ok",mode="educational-demo-only",timezone="Asia/Kolkata")
if __name__ == "__main__":
    app.run(host="0.0.0.0", port= int(__import__("os").environ.get("PORT", "8080")))
