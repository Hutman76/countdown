from datetime import datetime
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

TARGET_DATE = datetime(2026, 9, 1, 0, 0, 0)

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Countdown Timer</title>
    <!-- Tailwind CSS CDN -->
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-[#202020] text-white min-h-screen flex flex-col items-center justify-center p-4">

    <!-- Container -->
    <div class="text-center">
        <!-- Title -->
        <h1 id="title" class="text-2xl md:text-3xl font-bold mb-8">
            Countdown to September 1, 2026
        </h1>

        <!-- Countdown Boxes Container -->
        <div class="grid grid-cols-2 md:grid-cols-4 gap-4 max-w-2xl mx-auto">
            <!-- Days Box -->
            <div class="bg-white text-black p-6 rounded-lg shadow-md border-2 border-gray-300 w-32 flex flex-col items-center">
                <span id="days" class="text-5xl font-bold">0</span>
                <span class="text-gray-600 text-sm mt-2">Days</span>
            </div>

            <!-- Hours Box -->
            <div class="bg-white text-black p-6 rounded-lg shadow-md border-2 border-gray-300 w-32 flex flex-col items-center">
                <span id="hours" class="text-5xl font-bold">00</span>
                <span class="text-gray-600 text-sm mt-2">Hours</span>
            </div>

            <!-- Minutes Box -->
            <div class="bg-white text-black p-6 rounded-lg shadow-md border-2 border-gray-300 w-32 flex flex-col items-center">
                <span id="minutes" class="text-5xl font-bold">00</span>
                <span class="text-gray-600 text-sm mt-2">Minutes</span>
            </div>

            <!-- Seconds Box -->
            <div class="bg-white text-black p-6 rounded-lg shadow-md border-2 border-gray-300 w-32 flex flex-col items-center">
                <span id="seconds" class="text-5xl font-bold">00</span>
                <span class="text-gray-600 text-sm mt-2">Seconds</span>
            </div>
        </div>
    </div>

    <script>
        let targetTimestamp = null;

        function padZero(num) {
            return String(num).padStart(2, '0');
        }

        function updateUI(days, hours, minutes, seconds, isExpired, title) {
            document.getElementById('days').innerText = days;
            document.getElementById('hours').innerText = padZero(hours);
            document.getElementById('minutes').innerText = padZero(minutes);
            document.getElementById('seconds').innerText = padZero(seconds);

            if (isExpired) {
                document.getElementById('title').innerText = "September 1, 2026 has arrived!";
            } else if (title) {
                document.getElementById('title').innerText = title;
            }
        }

        async function fetchCountdown() {
            try {
                const response = await fetch('/api/countdown');
                const data = await response.json();
                
                targetTimestamp = data.target_timestamp;
                updateUI(data.days, data.hours, data.minutes, data.seconds, data.is_expired, data.title);
            } catch (err) {
                console.error("Failed to sync with API:", err);
            }
        }

        setInterval(() => {
            if (!targetTimestamp) return;

            const now = Math.floor(Date.now() / 1000);
            let diff = targetTimestamp - now;

            if (diff <= 0) {
                updateUI(0, 0, 0, 0, true);
                return;
            }

            const days = Math.floor(diff / 86400);
            diff %= 86400;
            const hours = Math.floor(diff / 3600);
            diff %= 3600;
            const minutes = Math.floor(diff / 60);
            const seconds = diff % 60;

            updateUI(days, hours, minutes, seconds, false);
        }, 1000);

        fetchCountdown();
    </script>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
def read_root():
    """Serves the frontend countdown UI directly."""
    return HTMLResponse(content=HTML_CONTENT)

@app.get("/api/countdown")
def get_countdown():
    """Returns calculated countdown data in JSON format."""
    now = datetime.now()
    delta = TARGET_DATE - now

    if delta.total_seconds() <= 0:
        return {
            "target_timestamp": int(TARGET_DATE.timestamp()),
            "days": 0,
            "hours": 0,
            "minutes": 0,
            "seconds": 0,
            "is_expired": True,
            "title": "September 1, 2026 has arrived!"
        }

    total_seconds = int(delta.total_seconds())

    days = total_seconds // 86400
    total_seconds %= 86400

    hours = total_seconds // 3600
    total_seconds %= 3600

    minutes = total_seconds // 60
    seconds = total_seconds % 60

    return {
        "target_timestamp": int(TARGET_DATE.timestamp()),
        "days": days,
        "hours": hours,
        "minutes": minutes,
        "seconds": seconds,
        "is_expired": False,
        "title": "Countdown to September 1, 2026"
    }