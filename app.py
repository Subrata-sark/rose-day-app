from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html>
<head>
    <title>Rose Day 🌹</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <style>
        body {
            margin: 0;
            background: linear-gradient(to right, #ff758c, #ff7eb3);
            font-family: Arial, sans-serif;
            color: white;
            text-align: center;
            overflow: hidden;
        }

        .container {
            margin-top: 80px;
            padding: 20px;
        }

        .card {
            background: rgba(255,255,255,0.15);
            padding: 25px;
            border-radius: 20px;
            max-width: 380px;
            margin: auto;
            box-shadow: 0 0 20px rgba(0,0,0,0.2);
        }

        h1 { font-size: 26px; }
        p { font-size: 18px; }

        button {
            padding: 10px 20px;
            font-size: 16px;
            border-radius: 20px;
            border: none;
            cursor: pointer;
            margin: 10px;
        }

        .next-btn, .yes-btn {
            background: white;
            color: #ff4f8b;
        }

        .no-btn {
            background: #ff4f8b;
            color: white;
            position: absolute;
        }

        .hidden {
            display: none;
        }

        .heart {
            position: absolute;
            bottom: -20px;
            font-size: 24px;
            animation: floatUp 6s linear infinite;
            opacity: 0.8;
        }

        @keyframes floatUp {
            0% { transform: translateY(0); opacity: 1; }
            100% { transform: translateY(-800px); opacity: 0; }
        }
    </style>
</head>

<body>

<audio id="bgMusic" loop>
    <source src="/static/love.mp3" type="audio/mpeg">
</audio>

<div class="container">

    <!-- PAGE 1 -->
    <div id="page1" class="card">
        <h1>Happy Rose Day 🌹 Mistu</h1>
        <p>
            This rose is not just a flower,<br>
            it’s my feelings for you 💖
        </p>
        <button class="next-btn" onclick="nextPage()">Next ➡️</button>
    </div>

    <!-- PAGE 2 -->
    <div id="page2" class="card hidden">
        <h1>Do you love me? ❤️</h1>

        <button class="yes-btn" onclick="sayYes()">YES</button>
        <button class="no-btn" id="noBtn">NO</button>
    </div>

    <!-- PAGE 3 -->
    <div id="page3" class="card hidden">
        <h1>I love you too ❤️</h1>
        <p>
            Today, tomorrow,<br>
            and always 💞
        </p>
    </div>

</div>

<script>
    const music = document.getElementById("bgMusic");
    const noBtn = document.getElementById("noBtn");

    function nextPage() {
        document.getElementById("page1").classList.add("hidden");
        document.getElementById("page2").classList.remove("hidden");
        music.play();   // ✅ music starts on user click
    }

    function sayYes() {
        document.getElementById("page2").classList.add("hidden");
        document.getElementById("page3").classList.remove("hidden");
    }

    // Move NO button when touched
    noBtn.addEventListener("mouseover", moveNo);
    noBtn.addEventListener("touchstart", moveNo);

    function moveNo() {
        const x = Math.random() * (window.innerWidth - 100);
        const y = Math.random() * (window.innerHeight - 100);
        noBtn.style.left = x + "px";
        noBtn.style.top = y + "px";
    }

    // Floating hearts
    function createHeart() {
        const heart = document.createElement("div");
        heart.className = "heart";
        heart.innerHTML = "❤️";
        heart.style.left = Math.random() * 100 + "vw";
        heart.style.animationDuration = (4 + Math.random() * 3) + "s";
        document.body.appendChild(heart);
        setTimeout(() => heart.remove(), 7000);
    }

    setInterval(createHeart, 400);
</script>

</body>
</html>
"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
