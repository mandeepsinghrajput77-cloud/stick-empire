with open("index.html", "r") as f:
    s = f.read()

naval_js = """
// 5. NAVAL SEA BATTLE ENGINE (Warships, Aircraft Carriers & Stealth Submarines)
let activeNaval = null;
const nCanvas = document.getElementById('navalCanvas'), nCtx = nCanvas.getContext('2d');

function startNavalBattle(id) {
  const target = countries.find(x => x.id === id);
  toggleModal('worldModal');
  document.getElementById('navalScreen').style.display = 'block';
  nCanvas.width = window.innerWidth; nCanvas.height = window.innerHeight;
  activeNaval = {
    country: target,
    yourHp: 1200,
    enemyHp: 1000 + Math.floor(target.gdp / 12),
    yourFleet: [
      { type: 'destroyer', x: 110, y: nCanvas.height * 0.55, hp: 300, cd: 0 },
      { type: 'sub', x: 150, y: nCanvas.height * 0.75, hp: 250, cd: 0 }
    ],
    enemyFleet: [
      { type: 'destroyer', x: nCanvas.width - 130, y: nCanvas.height * 0.55, hp: 300, cd: 0 },
      { type: 'carrier', x: nCanvas.width - 190, y: nCanvas.height * 0.55, hp: 500, cd: 0 },
      { type: 'sub', x: nCanvas.width - 160, y: nCanvas.height * 0.78, hp: 260, cd: 0 }
    ],
    torpedoes: [],
    enemyTimer: 0
  };
  requestAnimationFrame(updateNavalLoop);
}

function spawnNavalUnit(type) {
  if (!activeNaval) return;
  const costs = { destroyer: 500, carrier: 1200, sub: 800 };
  if (treasury < costs[type]) { alert("Naval funds kam hain!"); return; }
  treasury -= costs[type];
  const seaY = nCanvas.height * 0.55;
  activeNaval.yourFleet.push({
    type: type, x: 90 + Math.random()*50,
    y: type === 'sub' ? nCanvas.height * 0.74 + Math.random()*30 : seaY,
    hp: type === 'carrier' ? 600 : 300, cd: 0
  });
}

function fireTorpedo() {
  if (!activeNaval || treasury < 200) return;
  treasury -= 200;
  playBoom(180, 0.2);
  activeNaval.torpedoes.push({ x: 140, y: nCanvas.height * 0.74, vx: 8.5, side: 'you', dmg: 140 });
}

function exitNaval(won) {
  const c = activeNaval.country;
  document.getElementById('navalScreen').style.display = 'none';
  activeNaval = null;
  if (won) {
    const loot = Math.floor(c.gdp * 0.35);
    treasury += loot;
    showNews(`🚢 NAVAL VICTORY! Destroyed ${c.name}'s Fleet! +$${loot} Sea Blockade Loot!`);
    pushWorldNews(`🚢 SEA BATTLE: ${document.getElementById('nationName').innerText} Navy crushed ${c.name}'s Warships!`);
  }
}

function updateNavalLoop() {
  if (!activeNaval) return;
  const W = nCanvas.width, H = nCanvas.height, seaLine = H * 0.55;
  nCtx.fillStyle = '#090d16'; nCtx.fillRect(0, 0, W, seaLine);
  nCtx.fillStyle = '#0369a1'; nCtx.fillRect(0, seaLine, W, H - seaLine);
  nCtx.fillStyle = '#0c4a6e'; nCtx.fillRect(0, seaLine + 55, W, H - seaLine - 55); // Deep Underwater Zone

  function drawShip(u, isYou) {
    const dir = isYou ? 1 : -1;
    nCtx.fillStyle = isYou ? '#38bdf8' : '#ef4444';
    if (u.type === 'sub') {
      nCtx.beginPath(); nCtx.ellipse(u.x, u.y, 32, 8, 0, 0, Math.PI*2); nCtx.fill();
      nCtx.fillRect(u.x - 5, u.y - 14, 10, 8);
    } else if (u.type === 'carrier') {
      nCtx.fillRect(u.x - 45, seaLine - 12, 90, 14);
      nCtx.fillStyle = '#94a3b8'; nCtx.fillRect(u.x - 15, seaLine - 24, 22, 12);
    } else {
      nCtx.fillRect(u.x - 28, seaLine - 9, 56, 11);
      nCtx.fillRect(u.x - 8, seaLine - 18, 16, 9);
    }
  }

  activeNaval.yourFleet.forEach(u => {
    if (u.x < W * 0.4) u.x += 0.5;
    drawShip(u, true);
    u.cd++;
    if (u.cd > 75) { u.cd = 0; activeNaval.torpedoes.push({ x: u.x + 25, y: u.y, vx: 7.5, side: 'you', dmg: u.type==='carrier'?95:55 }); }
  });
  activeNaval.enemyFleet.forEach(u => {
    if (u.x > W * 0.6) u.x -= 0.5;
    drawShip(u, false);
    u.cd++;
    if (u.cd > 80) { u.cd = 0; activeNaval.torpedoes.push({ x: u.x - 25, y: u.y, vx: -7.5, side: 'enemy', dmg: u.type==='carrier'?85:50 }); }
  });

  for (let i = activeNaval.torpedoes.length - 1; i >= 0; i--) {
    const t = activeNaval.torpedoes[i]; t.x += t.vx;
    nCtx.fillStyle = t.side === 'you' ? '#fde047' : '#f97316';
    nCtx.fillRect(t.x, t.y - 2, 14, 4);
    if (t.side === 'you' && t.x >= W - 140) {
      activeNaval.enemyHp -= t.dmg; playBoom(140, 0.15); activeNaval.torpedoes.splice(i, 1);
    } else if (t.side === 'enemy' && t.x <= 140) {
      activeNaval.yourHp -= t.dmg; playBoom(140, 0.15); activeNaval.torpedoes.splice(i, 1);
    }
  }

  document.getElementById('navalYourHp').innerText = `Your Fleet: ${Math.max(0, activeNaval.yourHp)} HP`;
  document.getElementById('navalEnemyHp').innerText = `${activeNaval.country.name} Fleet: ${Math.max(0, activeNaval.enemyHp)} HP`;
  document.getElementById('navalCash').innerText = `Funds: $${Math.floor(treasury)}`;

  if (activeNaval.enemyHp <= 0) { exitNaval(true); return; }
  if (activeNaval.yourHp <= 0) { alert("Enemy Navy ne aapke fleet ko peeche dhakel diya!"); exitNaval(false); return; }
  requestAnimationFrame(updateNavalLoop);
}
"""

s = s.replace("function openWorldCup()", naval_js + "\nfunction openWorldCup()")

with open("index.html", "w") as f:
    f.write(s)
print("Mega 5 Part 3 Applied! Starting Server on 8098...")
