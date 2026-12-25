with open("index.html", "r") as f:
    s = f.read()

# 1. Add Live Terrorist Location & Dispatch Bar (Locate / Send Police / Send Army)
dispatch_bar = """
<div id="threatBar" style="display:none; position:fixed; top:38px; left:50%; transform:translateX(-50%); background:rgba(153,27,27,0.96); border:1px solid #fde047; padding:5px 10px; border-radius:9px; z-index:48; font-size:11px; font-weight:bold; align-items:center; gap:6px; flex-wrap:wrap; justify-content:center;">
  <span id="threatLocText">🚨 Terrorist Detected!</span>
  <button onclick="locateThreat()" style="background:#1e293b; border-color:#fde047; padding:3px 7px;">📍 Locate</button>
  <button onclick="dispatchPoliceToThreat()" style="background:#1d4ed8; border-color:#38bdf8; padding:3px 7px;">🚓 Send Police</button>
  <button onclick="dispatchArmyToThreat()" style="background:#15803d; border-color:#4ade80; padding:3px 7px;">🪖 Send Army</button>
</div>
"""
s = s.replace('<div id="newsTicker"></div>', '<div id="newsTicker"></div>' + dispatch_bar)

# 2. Add Helper Functions to Identify Exact Building/Zone & Dispatch Police or Army Commandos
dispatch_fns = """
let armyCommandos = [];
function getLocationName(x) {
  let nearest = 'Highway';
  let minDist = 99999;
  buildings.forEach(b => {
    const d = Math.abs(b.x - x);
    if (d < minDist) { minDist = d; nearest = b.name.split(' [')[0]; }
  });
  return minDist < 350 ? `Near ${nearest}` : (x > borderX ? 'At Border Outpost' : `Sector ${Math.floor(x/1000)}K px`);
}
function locateThreat() {
  if (terrorists.length > 0) jumpTo(terrorists[0].x);
  else if (criminals.length > 0) jumpTo(criminals[0].x);
}
function dispatchPoliceToThreat() {
  if (policeCount <= 0) { alert("Shehar mein koi Police nahi bachi! Build menu se Police bharti karo."); return; }
  const target = terrorists.length > 0 ? terrorists[0] : criminals[0];
  if (!target) return;
  policeCar.x = target.x - 55;
  jumpTo(target.x);
  showNews(`🚓 Police Squad reached ${getLocationName(target.x)}! Encounter Started!`);
}
function dispatchArmyToThreat() {
  if (myTotalArmy <= 0) { alert("Aapke paas koi Army nahi hai!"); return; }
  if (terrorists.length === 0) return;
  const target = terrorists[0];
  if (armyCommandos.length === 0) {
    const count = Math.min(4, myTotalArmy);
    for (let i = 0; i < count; i++) armyCommandos.push({ x: target.x - 90 - i*16, cd: 0 });
  } else {
    armyCommandos.forEach((c, i) => c.x = target.x - 80 - i*16);
  }
  jumpTo(target.x);
  showNews(`🪖 Army Special Squad deployed ${getLocationName(target.x)}!`);
}
"""
s = s.replace("function setBorderGuards()", dispatch_fns + "\nfunction setBorderGuards()")

# 3. Update Main Loop: Show Live Location Bar + Army Commando & Police Combat against Infiltrators
old_tbtn_check = """  const tBtn = document.getElementById('terrorFireBtn');
  if (tBtn) tBtn.style.display = terrorists.length > 0 ? 'block' : 'none';"""

new_tbtn_check = """  const tBtn = document.getElementById('terrorFireBtn');
  if (tBtn) tBtn.style.display = terrorists.length > 0 ? 'block' : 'none';
  const tBar = document.getElementById('threatBar');
  if (tBar) {
    if (terrorists.length > 0) {
      tBar.style.display = 'flex';
      const inside = terrorists[0].x < borderX;
      document.getElementById('threatLocText').innerText = inside
        ? `🚨 INFILTRATION: ${terrorists.length} Terrorists ${getLocationName(terrorists[0].x)}!`
        : `⚠️ ${terrorists.length} Terrorists attacking Border!`;
    } else {
      tBar.style.display = 'none';
      armyCommandos = [];
    }
  }
  // Army Commandos hunting Terrorists inside the City
  armyCommandos.forEach((cmd, idx) => {
    if (terrorists.length > 0) {
      const target = terrorists[0];
      const dist = target.x - cmd.x;
      if (Math.abs(dist) > 65) cmd.x += Math.sign(dist) * 2.4 * timeSpeed;
      else {
        target.hp -= 1.6 * timeSpeed;
        const csx = cmd.x - cameraX;
        ctx.fillStyle = '#fde047'; ctx.fillRect(csx + 12, groundY - 16, 10, 3);
        if (target.hp <= 0) { terrorists.splice(0, 1); treasury += 200; showNews('🪖 Army Eliminated Infiltrator! +$200'); }
      }
      drawStickman(cmd.x, groundY, '#4ade80', Date.now()*0.01 + idx, true);
    }
  });"""

s = s.replace(old_tbtn_check, new_tbtn_check)

# 4. Also allow Police to fight Terrorists if Police Car is near a Terrorist inside the city!
old_terror_combat = "if (borderGuards > 0 && Math.abs(tr.x - (borderX - 40)) < 65) {"
new_terror_combat = """if (policeCount > 0 && Math.abs(tr.x - policeCar.x) < 75) {
      tr.hp -= (0.8 + policeCount * 0.2) * timeSpeed;
      const psx = policeCar.x - cameraX;
      ctx.fillStyle = '#38bdf8'; ctx.fillRect(psx + 15, groundY - 14, 10, 3);
      if (tr.hp <= 0) { terrorists.splice(t, 1); treasury += 200; showNews('🚓 Police Eliminated Terrorist! +$200'); continue; }
    }
    if (borderGuards > 0 && Math.abs(tr.x - (borderX - 40)) < 65) {"""

s = s.replace(old_terror_combat, new_terror_combat)

with open("index.html", "w") as f:
    f.write(s)
print("Search & Destroy System Added! Starting Server on 8089...")
