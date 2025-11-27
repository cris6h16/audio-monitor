import os
import time
from pycaw.pycaw import AudioUtilities, IAudioMeterInformation
import requests

# ===== Configuración Telegram =====
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    data = {"chat_id": TELEGRAM_CHAT_ID, "text": message}
    try:
        requests.post(url, data=data)
        print("✅ Notificación enviada a Telegram:", message)
    except Exception as e:
        print("❌ Error enviando Telegram:", e)

threshold = 0.005
last_state = None
CHECK_INTERVAL = 5      # Intervalo total en segundos
SAMPLE_INTERVAL = 0.5   # Cada cuánto muestrear dentro del intervalo

while True:
    playing = False
    active_processes = []

    # Muestreo continuo dentro del intervalo
    start_time = time.time()
    while time.time() - start_time < CHECK_INTERVAL:
        sessions = AudioUtilities.GetAllSessions()
        for session in sessions:
            process_name = session.Process.name() if session.Process else "None"
            try:
                audio_meter = session._ctl.QueryInterface(IAudioMeterInformation)
                peak = audio_meter.GetPeakValue()
                if peak > threshold:
                    playing = True
                    if process_name not in active_processes:
                        active_processes.append(process_name)
            except Exception:
                continue
        time.sleep(SAMPLE_INTERVAL)

    # Decide si enviar notificación
    msg = None
    if last_state is None:
        msg = "Estado inicial detectado"
    elif last_state and not playing:
        msg = "⚠️ Audio se detuvo!"
    elif not last_state and playing:
        processes_str = ", ".join(active_processes)
        msg = f"🎵 Audio comenzó a reproducirse desde: {processes_str}"

    # Solo envía si hay mensaje
    if msg:
        send_telegram(msg)

    last_state = playing
