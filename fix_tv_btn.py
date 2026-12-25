with open("index.html", "r") as f:
    s = f.read()

# 1. Remove the wide bottom LIVE TV bar that blocks the road
old_bar_start = s.find('<div id="globalTvBar"')
if old_bar_start != -1:
    old_bar_end = s.find('</div>', old_bar_start) + 6
    s = s[:old_bar_start] + s[old_bar_end:]

# 2. Add a clean '📺 Live TV' button in the top HUD right next to World Cup & Mod
s = s.replace('<button onclick="openModEditor()" style="border-color:#c084fc; padding:3px 7px;">🛠️ Mod</button>',
              '<button onclick="openTvStudio()" id="tvHudBtn" style="background:#991b1b; border-color:#ef4444; color:#fff; padding:3px 8px;">📺 Live TV</button><button onclick="openModEditor()" style="border-color:#c084fc; padding:3px 7px;">🛠️ Mod</button>')

# 3. Flash the top '📺 Live TV' button briefly whenever breaking news arrives!
old_push = """  const el = document.getElementById('tvHeadline');
  if (el) el.innerText = headline;"""
new_push = """  const btn = document.getElementById('tvHudBtn');
  if (btn) { btn.innerText = '📺 LIVE NEWS!'; btn.style.borderColor = '#facc15'; setTimeout(() => { btn.innerText = '📺 Live TV'; btn.style.borderColor = '#ef4444'; }, 4000); }"""
s = s.replace(old_push, new_push)

with open("index.html", "w") as f:
    f.write(s)
print("Live TV Moved to Top HUD Button! Starting Server on 8097...")
