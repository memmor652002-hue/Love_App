# save as app.py
import streamlit as st
from streamlit.components.v1 import html

st.set_page_config(page_title="Love Page", page_icon="❤️", layout="wide")

# HTML + CSS + JS كله هنا
html_code = """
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
    left: 10px;
    transform: rotate(45deg);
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
</style>
</head>
<body>

<div class="heart" onclick="window.location.href='/love'">
    <div class="text typing">Open</div>
</div>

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
body { margin:0; overflow:hidden; background:black; display:flex;
justify-content:center; align-items:center; height:100vh;
color:pink; font-size:40px; text-align:center; font-family: Arial;}
</style>
</head>
<body>
I love you Mayora 😘
</body>
</html>
"""

# عرض الصفحة الرئيسية
html(html_code, height=600)

# عند الضغط على القلب، ممكن تعمل redirect:
# لكن في Streamlit لو عايز صفحة ثانية، ممكن تعمل button:
if st.button("Go to love page"):  
    html(love_html, height=400)
