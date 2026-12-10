import streamlit as st
import streamlit.components.v1 as components
import base64
import os

# -------------------------------------------------------------
# 1. PAGE CONFIG & DARK 2 AM STYLING
# -------------------------------------------------------------
st.set_page_config(
    page_title="for you ✨",
    page_icon="🦋",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;1,400;1,500&family=Inter:wght@300;400&display=swap');

    html, body, [data-testid="stAppViewContainer"] {
        background-color: #120C10;
        color: #F5EBE6;
        font-family: 'Inter', sans-serif;
    }
    header, footer, #MainMenu {visibility: hidden;}
    .block-container {
        padding-top: 1.2rem;
        padding-bottom: 2rem;
        max-width: 420px;
    }
    .top-title {
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.9rem;
        text-align: center;
        color: #F4D8DC;
        margin-bottom: 0.4rem;
        letter-spacing: 0.5px;
    }
    .note-box {
        text-align: center;
        margin-top: 6px;
        padding: 20px 22px;
        background: rgba(255, 240, 244, 0.04);
        border: 1px solid rgba(232, 180, 188, 0.22);
        border-radius: 18px;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
    }
    .note-quote {
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.55rem;
        font-style: italic;
        color: #F8E2E6;
        line-height: 1.45;
    }
    .note-sub {
        font-size: 0.78rem;
        color: #A68A90;
        margin-top: 10px;
        letter-spacing: 0.4px;
    }
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------------------
# 2. LOAD PHOTO & BACKGROUND MUSIC FROM REPO
# -------------------------------------------------------------
image_path = None
img_mime = "image/jpeg"
for candidate, mime in [
    ("her_photo.jpg", "image/jpeg"),
    ("her_photo.jpeg", "image/jpeg"),
    ("her_photo.png", "image/png"),
]:
    if os.path.exists(candidate):
        image_path = candidate
        img_mime = mime
        break

if not image_path:
    st.error("Upload `her_photo.jpg` (or `.png`) to the same GitHub folder as `app.py`.")
    st.stop()

with open(image_path, "rb") as f:
    img_base64 = base64.b64encode(f.read()).decode("utf-8")

audio_html = ""
has_audio = "false"
music_btn_display = "none"
if os.path.exists("song.mp3"):
    with open("song.mp3", "rb") as af:
        audio_base64 = base64.b64encode(af.read()).decode("utf-8")
    audio_html = f'<audio id="bgMusic" loop preload="auto"><source src="data:audio/mp3;base64,{audio_base64}" type="audio/mp3"></audio>'
    has_audio = "true"
    music_btn_display = "inline-block"

# -------------------------------------------------------------
# 3. HEADER & SYNCED BUTTERFLY + MUSIC EXPERIENCE
# -------------------------------------------------------------
st.markdown('<div class="top-title">for you ✨</div>', unsafe_allow_html=True)

html_code = f"""
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
  body {{
    margin: 0;
    padding: 0;
    background: #120C10;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    font-family: 'Georgia', serif;
  }}
  #stage {{
    position: relative;
    width: 330px;
    height: 420px;
    border-radius: 22px;
    overflow: hidden;
    box-shadow: 0 16px 42px rgba(214, 134, 152, 0.18);
    border: 1px solid rgba(244, 194, 200, 0.28);
    background: radial-gradient(circle at center, #23161E 0%, #120C10 100%);
  }}
  canvas {{
    display: block;
    width: 330px;
    height: 420px;
    cursor: pointer;
  }}
  #overlay {{
    position: absolute;
    inset: 0;
    background: radial-gradient(circle at center, rgba(35, 22, 30, 0.94) 0%, rgba(18, 12, 16, 0.98) 100%);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    z-index: 10;
    transition: opacity 0.8s ease;
  }}
  #overlay.hidden {{
    opacity: 0;
    pointer-events: none;
  }}
  .pulse-btn {{
    padding: 12px 26px;
    border-radius: 30px;
    border: 1px solid rgba(244, 194, 200, 0.55);
    background: rgba(244, 194, 200, 0.12);
    color: #F8E2E6;
    font-size: 15px;
    letter-spacing: 0.8px;
    box-shadow: 0 0 22px rgba(244, 194, 200, 0.22);
    animation: pulse 2.2s infinite ease-in-out;
  }}
  .overlay-hint {{
    margin-top: 12px;
    font-size: 11px;
    color: #A68A90;
    font-family: sans-serif;
    letter-spacing: 0.5px;
  }}
  @keyframes pulse {{
    0%, 100% {{ transform: scale(1); box-shadow: 0 0 18px rgba(244, 194, 200, 0.2); }}
    50% {{ transform: scale(1.04); box-shadow: 0 0 28px rgba(244, 194, 200, 0.4); }}
  }}
  .controls {{
    margin-top: 14px;
    display: flex;
    gap: 10px;
    justify-content: center;
  }}
  button {{
    background: rgba(244, 194, 200, 0.12);
    color: #F4C2C8;
    border: 1px solid rgba(244, 194, 200, 0.35);
    padding: 7px 16px;
    border-radius: 20px;
    font-size: 12px;
    letter-spacing: 0.5px;
    cursor: pointer;
    transition: all 0.25s ease;
  }}
  button:hover {{
    background: rgba(244, 194, 200, 0.25);
  }}
</style>
</head>
<body>

{audio_html}

<div id="stage">
  <canvas id="c" width="330" height="420"></canvas>
  <div id="overlay" onclick="startExperience()">
    <div class="pulse-btn">🦋 Tap to Open</div>
    <div class="overlay-hint">turn your sound on ✨</div>
  </div>
</div>

<div class="controls">
  <button onclick="restartAnimation()">🦋 Replay Reveal</button>
  <button id="musicBtn" onclick="toggleMusic()" style="display: {music_btn_display};">♫ Pause</button>
</div>

<script>
const canvas = document.getElementById('c');
const ctx = canvas.getContext('2d');
const W = canvas.width;
const H = canvas.height;
const hasAudio = {has_audio};

const img = new Image();
img.src = "data:{img_mime};base64,{img_base64}";

let particles = [];
let ambientButterflies = [];
let startTime = null;
let started = false;
let imgReady = false;

function fadeInAudio(audio) {{
  audio.volume = 0;
  audio.play().catch(() => {{}});
  let vol = 0;
  const fade = setInterval(() => {{
    vol = Math.min(0.85, vol + 0.05);
    audio.volume = vol;
    if (vol >= 0.85) clearInterval(fade);
  }}, 120);
}}

function startExperience() {{
  if (started) return;
  started = true;
  document.getElementById('overlay').classList.add('hidden');

  if (hasAudio) {{
    const audio = document.getElementById('bgMusic');
    if (audio) fadeInAudio(audio);
  }}

  if (imgReady) {{
    initParticles();
    requestAnimationFrame(animate);
  }}
}}

function toggleMusic() {{
  const audio = document.getElementById('bgMusic');
  const btn = document.getElementById('musicBtn');
  if (!audio) return;
  if (audio.paused) {{
    audio.play();
    btn.innerText = "♫ Pause";
  }} else {{
    audio.pause();
    btn.innerText = "🔇 Muted";
  }}
}}

function drawButterfly(ctx, x, y, size, angle, wingFlap, color, alpha) {{
  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(angle);
  ctx.globalAlpha = alpha;
  ctx.fillStyle = color;

  const flap = Math.abs(Math.sin(wingFlap)) * 0.85 + 0.15;

  ctx.beginPath();
  ctx.ellipse(-size * 0.55 * flap, -size * 0.25, size * 0.65 * flap, size * 0.45, -0.4, 0, Math.PI * 2);
  ctx.ellipse(-size * 0.45 * flap, size * 0.3, size * 0.45 * flap, size * 0.35, 0.4, 0, Math.PI * 2);
  ctx.fill();

  ctx.beginPath();
  ctx.ellipse(size * 0.55 * flap, -size * 0.25, size * 0.65 * flap, size * 0.45, 0.4, 0, Math.PI * 2);
  ctx.ellipse(size * 0.45 * flap, size * 0.3, size * 0.45 * flap, size * 0.35, -0.4, 0, Math.PI * 2);
  ctx.fill();

  ctx.restore();
}}

function initParticles() {{
  particles = [];
  ambientButterflies = [];
  startTime = performance.now();

  const off = document.createElement('canvas');
  off.width = W;
  off.height = H;
  const octx = off.getContext('2d');

  const scale = Math.max(W / img.width, H / img.height);
  const drawW = img.width * scale;
  const drawH = img.height * scale;
  const offsetX = (W - drawW) / 2;
  const offsetY = (H - drawH) / 2;

  octx.drawImage(img, offsetX, offsetY, drawW, drawH);
  const data = octx.getImageData(0, 0, W, H).data;

  const step = 6;
  for (let y = 0; y < H; y += step) {{
    for (let x = 0; x < W; x += step) {{
      const idx = (y * W + x) * 4;
      const r = data[idx];
      const g = data[idx + 1];
      const b = data[idx + 2];
      const a = data[idx + 3];

      if (a > 128) {{
        const edge = Math.floor(Math.random() * 4);
        let sx, sy;
        if (edge === 0) {{ sx = Math.random() * W; sy = -40; }}
        else if (edge === 1) {{ sx = W + 40; sy = Math.random() * H; }}
        else if (edge === 2) {{ sx = Math.random() * W; sy = H + 40; }}
        else {{ sx = -40; sy = Math.random() * H; }}

        particles.push({{
          x: sx,
          y: sy,
          tx: x,
          ty: y,
          color: `rgb(${{r}},${{g}},${{b}})`,
          size: Math.random() * 2.2 + 2.4,
          speed: Math.random() * 0.024 + 0.018,
          delay: Math.random() * 1400,
          flapPhase: Math.random() * Math.PI * 2,
          isButterfly: Math.random() < 0.15
        }});
      }}
    }}
  }}

  const palette = ["#F4C2C8", "#E8B4BC", "#F7DFC2", "#D98FA0"];
  for (let i = 0; i < 14; i++) {{
    ambientButterflies.push({{
      x: Math.random() * W,
      y: Math.random() * H,
      vx: (Math.random() - 0.5) * 0.85,
      vy: -(Math.random() * 0.55 + 0.25),
      size: Math.random() * 5 + 5.5,
      color: palette[i % palette.length],
      flapPhase: Math.random() * Math.PI * 2
    }});
  }}
}}

function animate(now) {{
  ctx.clearRect(0, 0, W, H);
  const elapsed = now - startTime;

  let photoAlpha = 0;
  if (elapsed > 3600) {{
    photoAlpha = Math.min(1, (elapsed - 3600) / 1800);
    const scale = Math.max(W / img.width, H / img.height);
    const drawW = img.width * scale;
    const drawH = img.height * scale;
    const offsetX = (W - drawW) / 2;
    const offsetY = (H - drawH) / 2;

    ctx.save();
    ctx.globalAlpha = photoAlpha;
    ctx.drawImage(img, offsetX, offsetY, drawW, drawH);
    ctx.restore();
  }}

  const particleAlpha = Math.max(0, 1 - photoAlpha * 0.92);
  if (particleAlpha > 0.02) {{
    for (let i = 0; i < particles.length; i++) {{
      const p = particles[i];
      if (elapsed > p.delay) {{
        p.x += (p.tx - p.x) * p.speed * 2.1;
        p.y += (p.ty - p.y) * p.speed * 2.1;
        p.flapPhase += 0.28;
      }}

      if (p.isButterfly) {{
        const angle = Math.atan2(p.ty - p.y, p.tx - p.x) + Math.PI / 2;
        drawButterfly(ctx, p.x, p.y, p.size * 1.4, angle, p.flapPhase, p.color, particleAlpha);
      }} else {{
        ctx.fillStyle = p.color;
        ctx.globalAlpha = particleAlpha;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.size * 0.65, 0, Math.PI * 2);
        ctx.fill();
      }}
    }}
    ctx.globalAlpha = 1;
  }}

  for (let b of ambientButterflies) {{
    b.x += b.vx + Math.sin(now * 0.002 + b.flapPhase) * 0.4;
    b.y += b.vy;
    b.flapPhase += 0.22;

    if (b.y < -20) {{ b.y = H + 20; b.x = Math.random() * W; }}
    if (b.x < -20) b.x = W + 20;
    if (b.x > W + 20) b.x = -20;

    drawButterfly(ctx, b.x, b.y, b.size, 0.2 * Math.sin(now * 0.003), b.flapPhase, b.color, 0.65);
  }}

  requestAnimationFrame(animate);
}}

canvas.addEventListener('click', () => {{
  if (started) restartAnimation();
}});

function restartAnimation() {{
  if (!started) {{
    startExperience();
  }} else {{
    initParticles();
  }}
}}

img.onload = () => {{
  imgReady = true;
  if (started) {{
    initParticles();
    requestAnimationFrame(animate);
  }}
}};
</script>
</body>
</html>
"""

components.html(html_code, height=480)

# -------------------------------------------------------------
# 4. QUOTE CARD BELOW THE REVEAL
# -------------------------------------------------------------
st.markdown("""
<div class="note-box">
    <div class="note-quote">"A soul that carries beauty, and a beauty that carries a soul"</div> <!-- EDIT QUOTE HERE -->
    <div class="note-sub">— ♡</div> <!-- EDIT SUBTITLE HERE -->
</div>
""", unsafe_allow_html=True)
