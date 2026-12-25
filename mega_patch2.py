with open("index.html", "r") as f:
    s = f.read()

# Add Air Defense state & Interception inside War Loop
s = s.replace("let myTotalArmy = 15, myTanks = 2, myJets = 2, myShips = 1;",
              "let myTotalArmy = 15, myTanks = 2, myJets = 2, myAirDef = 1; let terrorists = [];")

s = s.replace("function buyNavy() { if (treasury >= 1100) { treasury -= 1100; myShips++; } }",
              "function buyAirDefense() { if (treasury >= 1500) { treasury -= 1500; myAirDef++; showNews('🛡️ Anti-Missile Air Defense Deployed!'); } }")

# Anti-Missile Laser Interception in War Loop
old_missile_loop = "wCtx.beginPath(); wCtx.arc(m.x, m.y, 7, 0, Math.PI*2); wCtx.fill();"
new_missile_loop = """wCtx.beginPath(); wCtx.arc(m.x, m.y, 7, 0, Math.PI*2); wCtx.fill();
    if (m.side === 'enemy' && myAirDef > 0 && m.x < W * 0.45 && Math.random() < 0.04 * myAirDef) {
      wCtx.strokeStyle = '#38bdf8'; wCtx.lineWidth = 3; wCtx.beginPath(); wCtx.moveTo(60, ground - 90); wCtx.lineTo(m.x, m.y); wCtx.stroke();
      spawnBoom(m.x, m.y, 28); spawnDmg(m.x, m.y - 15, '🛡️ INTERCEPTED!', '#38bdf8');
      activeWar.missiles.splice(i, 1); continue;
    }"""
s = s.replace(old_missile_loop, new_missile_loop)

# Terrorist Attack + Enemy Counter-Invasion + Auto-Save in Main World Loop
old_hud_update = "const ampm = hour >= 12 ? 'PM' : 'AM', h12 = hour % 12 || 12;"
new_events_code = """// Random Terrorist Raid in City/Border
  if (Math.random() < 0.0012 * timeSpeed && terrorists.length === 0) {
    for (let t = 0; t < 4; t++) terrorists.push({ x: borderX + 80 + t*30, hp: 100 });
    showNews('⚠️ ALERT: Terrorist Squad infiltrating Border!', true);
  }
  for (let t = terrorists.length - 1; t >= 0; t--) {
    const tr = terrorists[t]; tr.x -= 1.2 * timeSpeed;
    drawStickman(tr.x, groundY, '#ef4444', Date.now()*0.012, true);
    if (myTotalArmy > 0 && Math.abs(tr.x - (borderX - 40)) < 45) {
      tr.x += 8; tr.hp -= 2 * timeSpeed;
      if (tr.hp <= 0) { terrorists.splice(t, 1); treasury += 150; }
    } else if (tr.x < borderX - 300) {
      treasury = Math.max(0, treasury - 2);
    }
  }
  // Random Enemy Nation Counter-Attack!
  if (!activeWar && Math.random() < 0.00025 * timeSpeed) {
    const attacker = countries.find(c => !c.conquered && c.army < myTotalArmy * 15);
    if (attacker) {
      showNews(`🚨 WAR ALERT: ${attacker.name} is invading your border!`, true);
      prepTarget = attacker;
      openAttackPrep(attacker.id);
    }
  }
  const ampm = hour >= 12 ? 'PM' : 'AM', h12 = hour % 12 || 12;"""
s = s.replace(old_hud_update, new_events_code)

# Auto-Save & Load System (localStorage)
autosave_js = """
function saveGame() {
  const data = {
    nation: document.getElementById('nationName').innerText,
    treasury, totalPopulation, myTotalArmy, myTanks, myJets, myAirDef, WORLD_WIDTH,
    conquered: countries.filter(c => c.conquered).map(c => c.name)
  };
  localStorage.setItem('stickEmpireSave', JSON.stringify(data));
}
function loadGame() {
  try {
    const raw = localStorage.getItem('stickEmpireSave');
    if (!raw) return;
    const d = JSON.parse(raw);
    if (d.nation) { document.getElementById('nationName').innerText = d.nation; document.getElementById('territorySwitch').options[0].text = '🏠 Home: ' + d.nation; }
    treasury = d.treasury ?? treasury; totalPopulation = d.totalPopulation ?? totalPopulation;
    myTotalArmy = d.myTotalArmy ?? myTotalArmy; myTanks = d.myTanks ?? myTanks;
    myJets = d.myJets ?? myJets; myAirDef = d.myAirDef ?? myAirDef; WORLD_WIDTH = d.WORLD_WIDTH ?? WORLD_WIDTH;
    (d.conquered || []).forEach(cname => {
      const c = countries.find(x => x.name === cname);
      if (c) { c.conquered = true; const opt = document.createElement('option'); opt.value = c.name; opt.text = '🚩 Annexed: ' + c.name; document.getElementById('territorySwitch').appendChild(opt); }
    });
  } catch(e) {}
}
loadGame();
setInterval(saveGame, 5000);
update();
"""
s = s.replace("update();", autosave_js)

with open("index.html", "w") as f:
    f.write(s)
print("Part B Applied! Starting Server on 8083...")
