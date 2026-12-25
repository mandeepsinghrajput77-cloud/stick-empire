with open("index.html", "r") as f:
    s = f.read()

# 1. Add Stock Market, Space Agency & Naval Battle buttons in Top HUD
s = s.replace('<button onclick="openWorldCup()" style="border-color:#facc15; color:#facc15; padding:3px 7px;">🏆 World Cup</button>',
              '<button onclick="openStockMarket()" style="border-color:#4ade80; color:#4ade80; padding:3px 6px;">📈 Stocks</button><button onclick="openSpaceAgency()" style="border-color:#38bdf8; color:#38bdf8; padding:3px 6px;">🚀 Space</button><button onclick="openResearchLab()" style="border-color:#c084fc; color:#c084fc; padding:3px 6px;">🎓 Tech</button><button onclick="openWorldCup()" style="border-color:#facc15; color:#facc15; padding:3px 6px;">🏆 Cup</button>')

# 2. Add Supreme Court & University buildings to city
s = s.replace("{ name: 'Police Station',       x: 2520, w: 120, h: 75, color: '#1d4ed8', type: 'police' },",
              "{ name: 'Police Station',       x: 2520, w: 120, h: 75, color: '#1d4ed8', type: 'police' },\n  { name: 'Supreme Court',        x: 2220, w: 130, h: 85, color: '#9333ea', type: 'court' },\n  { name: 'Science University',   x: 1750, w: 145, h: 80, color: '#0ea5e9', type: 'work' },")

# 3. Add Naval Sea Battle button in 190 Countries Modal
s = s.replace('<button onclick="openAttackPrep(${c.id})" style="background:#991b1b; border-color:#ef4444;">⚔️ Attack</button>',
              '<button onclick="startNavalBattle(${c.id})" style="background:#0369a1; border-color:#38bdf8;">🚢 Sea War</button><button onclick="openAttackPrep(${c.id})" style="background:#991b1b; border-color:#ef4444;">⚔️ Land</button>')

# 4. Add Anti-Corruption Raid Alert Bar + Modals for Stocks, Space, Tech & Naval Battle
extra_modals = """
<div id="scamBar" style="display:none; position:fixed; top:104px; left:50%; transform:translateX(-50%); background:rgba(126,34,206,0.96); border:2px solid #facc15; padding:5px 12px; border-radius:9px; z-index:48; font-size:11px; font-weight:bold; align-items:center; gap:8px;">
  <span id="scamText">⚖️ CORRUPTION ALERT: Officer embezzling funds at Bank!</span>
  <button onclick="conductCbiRaid()" style="background:#dc2626; border-color:#fde047; padding:4px 9px;">🚔 Anti-Corruption Raid!</button>
</div>

<div id="stockModal" class="modal" style="z-index:76; border-color:#4ade80;">
  <div style="display:flex; justify-content:space-between; border-bottom:1px solid #334155; padding-bottom:5px;">
    <b style="color:#4ade80;">📈 National Stock Exchange & Gold Market</b>
    <span onclick="toggleModal('stockModal')" style="color:#ef4444; font-weight:bold;">✖</span>
  </div>
  <div id="stockList" style="margin-top:8px;"></div>
</div>

<div id="spaceModal" class="modal" style="z-index:76; border-color:#38bdf8;">
  <div style="display:flex; justify-content:space-between; border-bottom:1px solid #334155; padding-bottom:5px;">
    <b style="color:#38bdf8;">🚀 Space Exploration & Moon/Mars Colonies</b>
    <span onclick="toggleModal('spaceModal')" style="color:#ef4444; font-weight:bold;">✖</span>
  </div>
  <div id="spaceBody" style="margin-top:8px; line-height:1.7;"></div>
</div>

<div id="techModal" class="modal" style="z-index:76; border-color:#c084fc;">
  <div style="display:flex; justify-content:space-between; border-bottom:1px solid #334155; padding-bottom:5px;">
    <b style="color:#c084fc;">🎓 University Scientist Research & Tech Tree</b>
    <span onclick="toggleModal('techModal')" style="color:#ef4444; font-weight:bold;">✖</span>
  </div>
  <div id="techBody" style="margin-top:8px;"></div>
</div>

<div id="navalScreen" style="display:none; position:fixed; inset:0; background:#020617; z-index:82;">
  <div style="position:fixed; top:0; left:0; right:0; height:36px; display:flex; justify-content:space-between; align-items:center; padding:0 12px; background:#0f172a; border-bottom:1px solid #38bdf8; font-size:11px; font-weight:bold; z-index:85;">
    <span style="color:#38bdf8;" id="navalYourHp">Your Fleet: 1000 HP</span>
    <span style="color:#facc15;" id="navalCash">Funds: $12000</span>
    <span style="color:#ef4444;" id="navalEnemyHp">Enemy Fleet: 1000 HP</span>
    <button onclick="exitNaval(false)" style="border-color:#ef4444; padding:3px 7px;">🏳️ Retreat</button>
  </div>
  <canvas id="navalCanvas"></canvas>
  <div style="position:fixed; bottom:0; left:0; right:0; height:46px; display:flex; justify-content:center; align-items:center; gap:8px; background:#0f172a; border-top:1px solid #38bdf8; z-index:85;">
    <button onclick="spawnNavalUnit('destroyer')" style="border-color:#38bdf8;">🚢 Destroyer ($500)</button>
    <button onclick="spawnNavalUnit('carrier')" style="border-color:#facc15;">🛳️ Aircraft Carrier ($1200)</button>
    <button onclick="spawnNavalUnit('sub')" style="border-color:#c084fc;">🔱 Stealth Sub ($800)</button>
    <button onclick="fireTorpedo()" style="background:#dc2626; border-color:#fff;">🚀 Launch Torpedo!</button>
  </div>
</div>
"""
s = s.replace('<div id="worldModal" class="modal">', extra_modals + '\n<div id="worldModal" class="modal">')

with open("index.html", "w") as f:
    f.write(s)
print("Mega 5 Part 1 Applied!")
