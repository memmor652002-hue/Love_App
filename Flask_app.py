from flask import Flask, render_template_string

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Love</title>
<style>
body {
    margin: 0;
    overflow: hidden;
    background: black;
    font-family: Arial;
}
.intro {
    position: absolute;
    width: 100%;
    height: 100%;
    background: black;
    color: white;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 30px;
    z-index: 10;
    cursor: pointer;
}
.stars {
    width: 100%;
    height: 100%;
    background: transparent url('https://www.transparenttextures.com/patterns/stardust.png') repeat;
    position: absolute;
    animation: moveStars 60s linear infinite;
}
@keyframes moveStars { from { background-position: 0 0; } to { background-position: 1000px 1000px; } }

.heart {
    position: absolute;
    top: 50%;
    left: 50%;
    width: 200px;
    height: 200px;
    background: red;
    transform: translate(-50%, -50%) rotate(-45deg);
    animation: beat 1s infinite;
    cursor: pointer;
}
@keyframes beat {
    0% { transform: translate(-50%, -50%) rotate(-45deg) scale(1); }
    50% { transform: translate(-50%, -50%) rotate(-45deg) scale(1.15); }
    100% { transform: translate(-50%, -50%) rotate(-45deg) scale(1); }
}
.heart::before,
.heart::after {
    content: "";
    position: absolute;
    width: 200px;
    height: 200px;
    background: red;
    border-radius: 50%;
}
.heart::before { top: -100px; }
.heart::after { left: 100px; }

.text {
    position: absolute;
    color: white;
    font-size: 28px;
    text-align: left;
    width: 80px;
    top: 50%;
    left: 10px; /* قريب من الحافة اليسرى للقلب */
    transform: rotate(45deg); /* نحافظ على ميل القلب */
    font-weight: bold;
    white-space: nowrap;
    overflow: hidden;
    border-right: 2px solid white;
}
.typing {
    width: 0;
    animation: typing 1s steps(4, end) forwards, blink 0.7s infinite;
}
@keyframes typing { to { width: 80px } }
@keyframes blink { 50% { border-color: transparent } }

.small-heart {
    position: absolute;
    font-size: 20px;
    animation: floatUp 5s linear infinite;
}
@keyframes floatUp {
    to { transform: translateY(-800px) scale(1.5); opacity: 0; }
}

.button {
    position: absolute;
    bottom: 40px;
    left: 50%;
    transform: translateX(-50%);
    padding: 10px 20px;
    background: red;
    color: white;
    border-radius: 20px;
    cursor: pointer;
}

.message {
    position: absolute;
    top: 20%;
    width: 100%;
    text-align: center;
    color: pink;
    font-size: 30px;
    display: none;
}
</style>
</head>
<body>

<div class="intro" onclick="startExperience()">
    Tap anywhere ❤️
</div>

<div class="stars"></div>

<div class="heart" onclick="goLovePage()">
    <div class="text typing">
        Open
    </div>
</div>

<div class="message" id="msg">
    💖 You are my whole world 💖
</div>

<button class="button" onclick="showMessage()">Click Me 🎁</button>

<script>
function startExperience() {
    document.querySelector(".intro").style.display = "none";
}

/* قلوب صغيرة */
setInterval(() => {
    let heart = document.createElement("div");
    heart.className = "small-heart";
    heart.innerHTML = "💖";
    heart.style.left = Math.random() * window.innerWidth + "px";
    heart.style.top = "100%";
    document.body.appendChild(heart);
    setTimeout(() => heart.remove(), 5000);
}, 300);

/* الزرار */
function showMessage() {
    document.getElementById("msg").style.display = "block";
}

/* عند الضغط على القلب، تروح للصفحة الثانية */
function goLovePage() {
    window.location.href = "/love";
}
</script>

</body>
</html>
"""

love_html = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Love Page</title>
<style>
body {
    margin:0;
    overflow:hidden;
    background:black;
    font-family:Arial,sans-serif;
    display:flex;
    justify-content:center;
    align-items:center;
    height:100vh;
    color:pink;
    font-size:40px;
    text-align:center;
}
</style>
</head>
<body>
I love you Mayora 😘
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html)

@app.route("/love")
def love():
    return render_template_string(love_html)

app.run()
