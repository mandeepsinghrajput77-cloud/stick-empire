with open("index.html", "r") as f:
    s = f.read()

# 1. Add Play Avatar Button & Age/HP Indicator in Top HUD
s = s.replace('<button id="bgmBtn" onclick="toggleMusic()" style="border-color:#34d399; color:#34d399; padding:3px 6px;">🎵 Music: OFF</button>',
              '<button id="avatarToggleBtn" onclick="toggleAvatarMode()" style="border-color:#f97316; color:#f97316; padding:3px 6px;">🕹️ Avatar: OFF</button><button id="bgmBtn" onclick="toggleMusic()" style="border-color:#34d399; color:#34d399; padding:3px 6px;">🎵 Music: OFF</button>')

# 2. Add Floating Touch Controls (Left, Right, Jump, Shoot) & Avatar Status Bar
avatar_controls_html = """
<div id="avatarHudBar" style="display:none; position:fixed; bottom:52px; left:50%; transform:translateX(-50%); background:rgba(15,23,42,0.92); border:1px solid #f97316; padding:4px 12px; border-radius:8px; z-index:46; font-size:11px; font-weight:bold; gap:12px;">
  <span id="avNameAge" style="color:#facc15;">👑 Leader Vikram (Age: 25)</span>
  <span id="avHpText" style="color:#4ade80;">❤️ HP: 100/100</span>
</div>
<div id="avatarPad" style="display:none; position:fixed; bottom:46px; left:12px; right:12px; justify-content:space-between; pointer-events:none; z-index:47;">
  <div style="display:flex; gap:10px; pointer-events:auto;">
    <button onpointerdown="avInput.left=true" onpointerup="avInput.left=false" onpointerleave="avInput.left=false" style="padding:12px 18px; font-size:16px; background:rgba(30,41,59,0.9);">◀️</button>
    <button onpointerdown="avInput.right=true" onpointerup="avInput.right=false" onpointerleave="avInput.right=false" style="padding:12px 18px; font-size:16px; background:rgba(30,41,59,0.9);">▶️</button>
    <button onpointerdown="jumpAvatar()" style="padding:12px 15px; font-size:13px; border-color:#4ade80; background:rgba(30,41,59,0.9);">⬆️ Jump</button>
  </div>
  <div style="pointer-events:auto;">
    <button onpointerdown="shootAvatarGun()" style="padding:12px 20px; font-size:14px; background:#dc2626; border:2px solid #fde047;">🔫 SHOOT</button>
  </div>
</div>

<div id="deathModal" class="modal" style="z-index:95; border-color:#ef4444; max-width:380px;">
  <div style="border-bottom:1px solid #ef4444; padding-bottom:6px; color:#ef4444; font-weight:bold; font-size:13px;">⚰️ YOUR AVATAR DIED!</div>
  <p id="deathReason" style="margin:8px 0; color:#cbd5e1; font-size:12px;"></p>
  <div style="margin:8px 0;">
    New Successor Name:<br>
    <input type="text" id="newAvName" value="Aryan" style="width:100%; padding:6px; margin-top:4px;">
  </div>
  <button onclick="spawnNewAvatar()" style="width:100%; background:#15803d; border-color:#4ade80; padding:8px; font-size:12px;">👑 Take Oath as New Leader</button>
</div>
"""
s = s.replace('<div id="controls">', avatar_controls_html + '\n<div id="controls">')

with open("index.html", "w") as f:
    f.write(s)
print("Avatar Part 1 Applied!")
