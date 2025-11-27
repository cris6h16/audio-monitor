# Audio Monitor

A simple Python script for Windows that detects audio playback across all processes and sends Telegram notifications when audio starts or stops.

## How to Use

1. Clone the repository:

   ```bash
   git clone <repo-url>
   cd <repo-folder>
   ```

2. Open the `run.bat` file and **replace the placeholders** with your Telegram credentials:

   ```batch
   set TELEGRAM_BOT_TOKEN=XXXXXXXXX
   set TELEGRAM_CHAT_ID=XXXXXXXXX
   ```

3. Save the `.bat` file and **double-click it** to run. The script will:

   * Create a virtual environment if it doesn't exist.
   * Install the required Python dependencies.
   * Start monitoring audio and send notifications via Telegram.

## Notes

* The script continuously monitors audio and will send notifications only when audio starts or stops.
* Default thresholds and intervals can be adjusted in `audio-monitor.py`:

  ```python
  THRESHOLD = 0.005
  CHECK_INTERVAL = 5
  SAMPLE_INTERVAL = 0.5
  ```