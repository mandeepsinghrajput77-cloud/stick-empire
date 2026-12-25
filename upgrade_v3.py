with open("index.html", "r") as f:
    s = f.read()

# 1. Fix Money Glitch (Stable Tabular Numbers + Fixed Min-Width)
s = s.replace('id="cash" style="color:#facc15;"',
              'id="cash" style="color:#facc15; min-width:68px; display:inline-block; font-variant-numeric:tabular-nums;"')

# 2. Add Rename Button for Annexed Countries & Allow Renaming Active Territory
old_annexed_btn = """${c.conquered ? `<button onclick="visitAnnexed('${c.name}')" style="border-color:#c084fc;">✈️ Visit</button>` : `"""
new_annexed_btn = """${c.conquered ? `<div style="display:flex; gap:4px;"><button onclick="renameAnnexed(${c.id})" style="border-color:#facc15;">✏️ Rename</button><button onclick="visitAnnexed('${c.name}')" style="border-color:#c084fc;">✈️ Visit</button></div>` : `"""
s = s.replace(old_annexed_btn, new_annexed_btn)

rename_fn = """
function renameAnnexed(id) {
  const c = countries.find(x => x.id === id);
  if (!c) return;
  const oldName = c.name;
  const nn = prompt("Is jeete hue desh ka naya naam likho:", oldName);
  if (nn && nn.trim()) {
    c.name = nn.trim();
    const sel = document.getElementById('territorySwitch');
    for (let i = 0; i < sel.options.length; i++) {
      if (sel.options[i].value === oldName) {
        sel.options[i].value = c.name;
        sel.options[i].text = '🚩 Annexed: ' + c.name;
      }
    }
    if (activeTerritory === oldName) activeTerritory = c.name;
    renderWorldList();
    saveGame();
  }
}
"""
s = s.replace("function visitAnnexed(name)", rename_fn + "\nfunction visitAnnexed(name)")

# 3. Add Floating 'SHOOT TERRORISTS!' Button + Mutual Gunfight where Terrorists can kill your Soldiers!
s = s.replace('<div id="newsTicker"></div>',
              '<div id="newsTicker"></div><button id="terrorFireBtn" onclick="shootTerrorists()" style="display:none; position:fixed; bottom:54px; right:14px; background:#dc2626; border:2px solid #fde047; color:#fff; padding:10px 16px; font-size:13px; border-radius:10px; z-index:45; box-shadow:0 0 15px #ef4444;">🔥 SHOOT TERRORISTS!</button>')

terror_combat_code = """
let terrorBullets = [], terrorKillTimer = 0;
function shootTerrorists() {
  if (terrorists.length === 0) return;
  jumpTo(terrorists[0].x - 80);
  playBoom(320, 0.12);
  for (let i = 0; i < 3; i++) {
    terrorBullets.push({ x: borderX - 35, y: canvas.height - 76 - i*3, vx: 12 });
  }
}
"""
s = s.replace("let timeMinutes = 360", terror_combat_code + "\nlet timeMinutes = 360")

old_terror_loop = """  for (let t = terrorists.length - 1; t >= 0; t--) {
    const tr = terrorists[t]; tr.x -= 1.2 * timeSpeed;
    drawStickman(tr.x, groundY, '#ef4444', Date.now()*0.012, true);
    if (myTotalArmy > 0 && Math.abs(tr.x - (borderX - 40)) < 45) {
      tr.x += 8; tr.hp -= 2 * timeSpeed;
      if (tr.hp <= 0) { terrorists.splice(t, 1); treasury += 150; }
    } else if (tr.x < borderX - 300) {
      treasury = Math.max(0, treasury - 2);
    }
  }"""

new_terror_loop = """  const tBtn = document.getElementById('terrorFireBtn');
  if (tBtn) tBtn.style.display = terrorists.length > 0 ? 'block' : 'none';
  for (let b = terrorBullets.length - 1; b >= 0; b--) {
    const tb = terrorBullets[b]; tb.x += tb.vx;
    const sx = tb.x - cameraX;
    ctx.fillStyle = '#fde047'; ctx.fillRect(sx, groundY - 16, 10, 3);
    const hitT = terrorists.find(tr => Math.abs(tr.x - tb.x) < 22);
    if (hitT) {
      hitT.hp -= 45; terrorBullets.splice(b, 1);
      if (hitT.hp <= 0) { terrorists.splice(terrorists.indexOf(hitT), 1); treasury += 200; showNews('🎯 Terrorist Eliminated! +$200'); }
      continue;
    }
    if (tb.x > borderX + 600) terrorBullets.splice(b, 1);
  }
  for (let t = terrorists.length - 1; t >= 0; t--) {
    const tr = terrorists[t]; tr.x -= 1.1 * timeSpeed;
    drawStickman(tr.x, groundY, '#ef4444', Date.now()*0.012, true);
    if (myTotalArmy > 0 && Math.abs(tr.x - (borderX - 40)) < 65) {
      tr.x += 12;
      tr.hp -= 0.8 * timeSpeed;
      // Enemy muzzle flash & chance to kill your soldier!
      const sx = tr.x - cameraX;
      ctx.fillStyle = '#f97316'; ctx.fillRect(sx - 16, groundY - 16, 8, 3);
      terrorKillTimer += timeSpeed;
      if (terrorKillTimer > 140) {
        terrorKillTimer = 0;
        myTotalArmy = Math.max(0, myTotalArmy - 1);
        showNews('💀 A Border Soldier was killed by Terrorists! Tap FIRE!', true);
      }
      if (tr.hp <= 0) { terrorists.splice(t, 1); treasury += 150; }
    } else if (tr.x < borderX - 250) {
      treasury = Math.max(0, treasury - 2);
    }
  }"""

s = s.replace(old_terror_loop, new_terror_loop)

with open("index.html", "w") as f:
    f.write(s)
print("Upgrade V3 Done! Starting Server on 8084...")
