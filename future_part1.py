with open("index.html", "r") as f:
    s = f.read()

# 1. Add REC 15s Viral Clip Button + Mod Editor Button in Top HUD
s = s.replace('<button onclick="goLandscape()" style="padding:3px 6px;">Full</button>',
              '<button id="recBtn" onclick="recordViralClip()" style="background:#991b1b; border-color:#facc15; padding:3px 7px;">🔴 REC 15s</button><button onclick="openModEditor()" style="border-color:#c084fc; padding:3px 7px;">🛠️ Mod</button><button onclick="goLandscape()" style="padding:3px 6px;">Full</button>')

# 2. Add Future Tech (2027-2032) Weapons in War Screen & Build Menu
s = s.replace('<button onclick="fireWarMissile()" style="border-color:#f97316;">🚀 Missile ($600)</button>',
              '<button onclick="deployDroneSwarm()" style="border-color:#38bdf8;">🤖 AI Drones ($450)</button><button onclick="fireHypersonic()" style="border-color:#f97316;">⚡ Hypersonic ($1100)</button>')

s = s.replace('<button onclick="buyAirDefense()">🛡️ Air Defense ($1500)</button>',
              '<button onclick="buyAirDefense()">🛡️ Air Def ($1500)</button><button onclick="launchSatellite()">🛰️ Space Sat ($2500)</button><button onclick="constructIndustry(\'Solar Grid\', \'chips\', \'#22c55e\', 1000)">☀️ Green Solar ($1000)</button>')

# 3. Add Cyber Hack Button to every Country in 190 Countries Modal
s = s.replace('<button onclick="openSummit(${c.id})" style="border-color:#4ade80;">🤝 Deal</button>',
              '<button onclick="cyberHack(${c.id})" style="border-color:#c084fc;">💻 Hack</button><button onclick="openSummit(${c.id})" style="border-color:#4ade80;">🤝 Deal</button>')

# 4. Add Custom Scenario & Modding Modal
mod_modal = """
<div id="modModal" class="modal" style="z-index:75; border-color:#c084fc;">
  <div style="display:flex; justify-content:space-between; border-bottom:1px solid #334155; padding-bottom:5px;">
    <b style="color:#c084fc;">🛠️ Custom Scenario & Map Modder (2027–2032)</b>
    <span onclick="toggleModal('modModal')" style="color:#ef4444; font-weight:bold;">✖</span>
  </div>
  <div style="margin:8px 0; display:flex; gap:6px; flex-wrap:wrap; align-items:center;">
    <select id="modCountrySelect" onchange="loadModCountry()" style="width:140px;"></select>
    Flag: <input type="text" id="modFlag" value="🇮🇳" style="width:45px;">
    Name: <input type="text" id="modName" style="width:110px;">
    Army: <input type="number" id="modArmy" style="width:70px;">
    <button onclick="saveModCountry()" style="background:#15803d; border-color:#4ade80;">✅ Apply</button>
  </div>
  <div style="margin-top:8px; border-top:1px solid #334155; padding-top:8px; display:flex; gap:6px; flex-wrap:wrap;">
    <button onclick="exportModCode()" style="border-color:#38bdf8;">📤 Export Scenario Code</button>
    <button onclick="importModCode()" style="border-color:#facc15;">📥 Import Friend's Mod</button>
    <button onclick="loadWW3Preset()" style="background:#991b1b; border-color:#ef4444;">🔥 Load 2030 WW3 Preset</button>
  </div>
</div>
"""
s = s.replace('<div id="worldModal" class="modal">', mod_modal + '\n<div id="worldModal" class="modal">')

with open("index.html", "w") as f:
    f.write(s)
print("Future Part 1 Applied!")
