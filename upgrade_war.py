with open("index.html", "r") as f:
    code = f.read()

start_idx = code.find("function updateWarLoop()")
end_idx = code.find("const buildings = [")

if start_idx == -1 or end_idx == -1:
    print("Error: Block not found")
    exit()

new_war_code = """const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
function playBoom(freq = 120, dur = 0.25) {
  try {
    if (audioCtx.state === 'suspended') audioCtx.resume();
    const osc = audioCtx.createOscillator(), gain = audioCtx.createGain();
    osc.type = 'sawtooth'; osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
    osc.frequency.exponentialRampToValueAtTime(25, audioCtx.currentTime + dur);
    gain.gain.setValueAtTime(0.18, audioCtx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.01, audioCtx.currentTime + dur);
    osc.connect(gain); gain.connect(audioCtx.destination);
    osc.start(); osc.stop(audioCtx.currentTime + dur);
  } catch(e) {}
}

let explosions = [], dmgTexts = [], shakeTime = 0, cmdX = 110;
function spawnBoom(x, y, size = 28, color = '#f97316') {
  explosions.push({ x, y, r: 4, maxR: size, color, alpha: 1 });
  if (size >= 25) shakeTime = 10;
  playBoom(size >= 30 ? 95 : 220, size >= 30 ? 0.35 : 0.12);
}
function spawnDmg(x, y, txt, col = '#fde047') { dmgTexts.push({ x, y, txt, col, life: 35 }); }

playerFireGun = function() {
  if (!activeWar) return;
  const ground = warCanvas.height - 65;
  cmdX = Math.min(warCanvas.width * 0.45, cmdX + 8);
  playBoom(340, 0.1);
  for (let i = 0; i < 3; i++) activeWar.bullets.push({ x: cmdX + 18, y: ground - 18 - i*4, vx: 14, side: 'you', dmg: 26, heavy: true });
};

function updateWarLoop() {
  if (!activeWar) return;
  const W = warCanvas.width, H = warCanvas.height, ground = H - 65;
  wCtx.save();
  if (shakeTime > 0) { shakeTime--; wCtx.translate((Math.random()-0.5)*10, (Math.random()-0.5)*10); }

  wCtx.fillStyle = '#0f0c1d'; wCtx.fillRect(0, 0, W, H);
  wCtx.fillStyle = '#1e1b4b';
  for (let m = 0; m < 5; m++) { wCtx.beginPath(); wCtx.moveTo(m*220, ground); wCtx.lineTo(m*220+110, ground-110); wCtx.lineTo(m*220+220, ground); wCtx.fill(); }
  wCtx.fillStyle = '#15803d'; wCtx.fillRect(0, ground, W, 10);
  wCtx.fillStyle = '#1e293b'; wCtx.fillRect(0, ground + 10, W, 55);

  wCtx.fillStyle = '#1d4ed8'; wCtx.fillRect(18, ground - 95, 62, 95);
  wCtx.fillStyle = '#92400e'; wCtx.fillRect(82, ground - 16, 22, 16);
  wCtx.fillStyle = '#fff'; wCtx.font = 'bold 10px sans-serif'; wCtx.textAlign = 'center';
  wCtx.fillText('Your Base', 49, ground - 102);

  wCtx.strokeStyle = '#38bdf8'; wCtx.lineWidth = 3;
  wCtx.beginPath(); wCtx.arc(cmdX, ground - 26, 5, 0, Math.PI*2); wCtx.stroke();
  wCtx.beginPath(); wCtx.moveTo(cmdX, ground - 21); wCtx.lineTo(cmdX, ground - 9); wCtx.lineTo(cmdX - 5, ground); wCtx.moveTo(cmdX, ground - 9); wCtx.lineTo(cmdX + 5, ground); wCtx.stroke();
  wCtx.fillStyle = '#facc15'; wCtx.fillRect(cmdX - 2, ground - 18, 18, 4);

  activeWar.enemyBuildings.forEach(eb => {
    wCtx.fillStyle = eb.color; wCtx.fillRect(eb.x - eb.w/2, ground - eb.h, eb.w, eb.h);
    wCtx.fillStyle = '#fff'; wCtx.font = '9px sans-serif'; wCtx.fillText(eb.name, eb.x, ground - eb.h - 4);
  });

  activeWar.enemyCivilians.forEach(civ => {
    civ.x += civ.dir * 1.1; civ.phase += 0.25;
    if (civ.x > W - 70) civ.dir = -1; if (civ.x < W - 300) civ.dir = 1;
    const sw = Math.sin(civ.phase) * 5;
    wCtx.strokeStyle = '#facc15'; wCtx.lineWidth = 1.8;
    wCtx.beginPath(); wCtx.arc(civ.x, ground - 20, 3.5, 0, Math.PI*2); wCtx.stroke();
    wCtx.beginPath(); wCtx.moveTo(civ.x, ground - 16); wCtx.lineTo(civ.x, ground - 8); wCtx.lineTo(civ.x - sw, ground); wCtx.moveTo(civ.x, ground - 8); wCtx.lineTo(civ.x + sw, ground); wCtx.stroke();
  });
  activeWar.enemySpawnTimer++;
  if (activeWar.enemySpawnTimer > 90) {
    activeWar.enemySpawnTimer = 0;
    const r = Math.random(), etype = r < 0.55 ? 'infantry' : (r < 0.85 ? 'tank' : 'jet');
    activeWar.enemyUnits.push({
      type: etype, x: W - 90, y: etype === 'jet' ? 70 + Math.random()*30 : ground,
      hp: etype === 'tank' ? 240 : (etype === 'jet' ? 130 : 75), maxHp: etype === 'tank' ? 240 : (etype === 'jet' ? 130 : 75),
      speed: etype === 'jet' ? 3.8 : (etype === 'tank' ? 1.1 : 1.5),
      range: etype === 'jet' ? 170 : (etype === 'tank' ? 160 : 90),
      dmg: etype === 'tank' ? 20 : (etype === 'jet' ? 24 : 8), cd: 0
    });
  }
  activeWar.enemyMissileTimer++;
  if (activeWar.enemyMissileTimer > 360) {
    activeWar.enemyMissileTimer = 0;
    activeWar.missiles.push({ x: W - 100, y: ground - 80, vx: -8.5, vy: -5.8, side: 'enemy' });
  }

  function processUnits(list, enemiesList, isYou) {
    for (let i = list.length - 1; i >= 0; i--) {
      const u = list[i], dir = isYou ? 1 : -1;
      if (!u.maxHp) u.maxHp = u.hp;
      let target = enemiesList.find(e => Math.abs(e.x - u.x) <= u.range);
      const baseDist = isYou ? (W - 95 - u.x) : (u.x - 80);
      if (target || baseDist <= u.range) {
        u.cd++;
        if (u.cd > 24) { u.cd = 0; activeWar.bullets.push({ x: u.x + dir*15, y: u.y - (u.type==='jet'?0:14), vx: dir*10, side: isYou?'you':'enemy', dmg: u.dmg, heavy: u.type!=='infantry' }); }
      } else { u.x += dir * u.speed; }

      wCtx.strokeStyle = isYou ? '#38bdf8' : '#ef4444'; wCtx.fillStyle = wCtx.strokeStyle; wCtx.lineWidth = 2.2;
      if (u.type === 'infantry') {
        const sw = Math.sin(Date.now()*0.016 + i) * 5;
        wCtx.beginPath(); wCtx.arc(u.x, u.y - 23, 4.2, 0, Math.PI*2); wCtx.stroke();
        wCtx.beginPath(); wCtx.moveTo(u.x, u.y - 18); wCtx.lineTo(u.x, u.y - 8); wCtx.lineTo(u.x - sw, u.y); wCtx.moveTo(u.x, u.y - 8); wCtx.lineTo(u.x + sw, u.y); wCtx.stroke();
        wCtx.fillRect(u.x, u.y - 15, dir * 13, 3);
      } else if (u.type === 'tank') {
        wCtx.fillRect(u.x - 22, u.y - 14, 44, 14); wCtx.fillRect(u.x - 11, u.y - 22, 22, 8); wCtx.fillRect(u.x + dir*10, u.y - 19, dir*18, 4);
      } else {
        wCtx.beginPath(); wCtx.moveTo(u.x + dir*20, u.y); wCtx.lineTo(u.x - dir*15, u.y - 7); wCtx.lineTo(u.x - dir*15, u.y + 7); wCtx.fill();
      }
      const hpPct = Math.max(0, u.hp / u.maxHp);
      wCtx.fillStyle = '#000'; wCtx.fillRect(u.x - 14, u.y - 33, 28, 4);
      wCtx.fillStyle = isYou ? '#4ade80' : '#ef4444'; wCtx.fillRect(u.x - 14, u.y - 33, 28 * hpPct, 4);
      if (u.hp <= 0) { spawnBoom(u.x, u.y - 12, u.type==='infantry'?18:34); list.splice(i, 1); }
    }
  }
  processUnits(activeWar.yourUnits, activeWar.enemyUnits, true);
  processUnits(activeWar.enemyUnits, activeWar.yourUnits, false);

  for (let i = activeWar.bullets.length - 1; i >= 0; i--) {
    const b = activeWar.bullets[i]; b.x += b.vx;
    wCtx.fillStyle = b.side === 'you' ? '#fde047' : '#fb923c';
    wCtx.fillRect(b.x, b.y, b.heavy ? 14 : 9, b.heavy ? 4 : 3);
    const targets = b.side === 'you' ? activeWar.enemyUnits : activeWar.yourUnits;
    const hit = targets.find(t => Math.abs(t.x - b.x) < 20);
    if (hit) { hit.hp -= b.dmg; spawnBoom(b.x, b.y, b.heavy ? 20 : 10); spawnDmg(hit.x, hit.y - 35, `-${b.dmg}`); activeWar.bullets.splice(i, 1); continue; }
    if (b.side === 'you' && b.x >= W - 95) { activeWar.enemyBaseHp -= b.dmg; spawnBoom(b.x, b.y, 16); spawnDmg(W - 95, ground - 85, `-${b.dmg}`); activeWar.bullets.splice(i, 1); }
    else if (b.side === 'enemy' && b.x <= 80) { activeWar.yourBaseHp -= b.dmg; spawnBoom(b.x, b.y, 16); spawnDmg(65, ground - 95, `-${b.dmg}`, '#ef4444'); activeWar.bullets.splice(i, 1); }
  }

  for (let i = activeWar.missiles.length - 1; i >= 0; i--) {
    const m = activeWar.missiles[i]; m.x += m.vx; m.y += m.vy; m.vy += 0.14;
    wCtx.fillStyle = 'rgba(255,255,255,0.4)'; wCtx.beginPath(); wCtx.arc(m.x - m.vx*1.5, m.y - m.vy*1.5, 4, 0, Math.PI*2); wCtx.fill();
    wCtx.fillStyle = m.side === 'you' ? '#38bdf8' : '#ef4444';
    wCtx.beginPath(); wCtx.arc(m.x, m.y, 7, 0, Math.PI*2); wCtx.fill();
    if (m.y >= ground || (m.side === 'you' && m.x >= W - 95) || (m.side === 'enemy' && m.x <= 80)) {
      spawnBoom(m.x, ground - 15, 55, '#ef4444');
      if (m.side === 'you') { activeWar.enemyBaseHp -= 240; spawnDmg(m.x, ground - 60, '-240 BOOM!', '#f97316'); activeWar.enemyUnits.forEach(e => { if (Math.abs(e.x - m.x) < 140) e.hp -= 180; }); }
      else { activeWar.yourBaseHp -= 160; spawnDmg(m.x, ground - 60, '-160 HIT!', '#ef4444'); activeWar.yourUnits.forEach(u => { if (Math.abs(u.x - m.x) < 140) u.hp -= 130; }); }
      activeWar.missiles.splice(i, 1);
    }
  }

  for (let i = explosions.length - 1; i >= 0; i--) {
    const ex = explosions[i]; ex.r += 2.2; ex.alpha -= 0.06;
    wCtx.fillStyle = `rgba(249, 115, 22, ${Math.max(0, ex.alpha)})`; wCtx.beginPath(); wCtx.arc(ex.x, ex.y, ex.r, 0, Math.PI*2); wCtx.fill();
    wCtx.fillStyle = `rgba(254, 240, 138, ${Math.max(0, ex.alpha)})`; wCtx.beginPath(); wCtx.arc(ex.x, ex.y, ex.r * 0.55, 0, Math.PI*2); wCtx.fill();
    if (ex.alpha <= 0) explosions.splice(i, 1);
  }
  for (let i = dmgTexts.length - 1; i >= 0; i--) {
    const d = dmgTexts[i]; d.y -= 0.8; d.life--;
    wCtx.fillStyle = d.col; wCtx.font = 'bold 12px sans-serif'; wCtx.fillText(d.txt, d.x, d.y);
    if (d.life <= 0) dmgTexts.splice(i, 1);
  }
  wCtx.restore();
  document.getElementById('warYourName').innerText = `${document.getElementById('nationName').innerText}: ${Math.max(0, activeWar.yourBaseHp)} HP`;
  document.getElementById('warEnemyName').innerText = `${activeWar.country.name}: ${Math.max(0, activeWar.enemyBaseHp)} HP`;
  document.getElementById('warCash').innerText = `Funds: $${Math.floor(treasury)}`;
  if (activeWar.enemyBaseHp <= 0) { cmdX = 110; exitWar(true); return; }
  if (activeWar.yourBaseHp <= 0) { cmdX = 110; alert("Enemy counter-attack ne aapki sena ko rok diya!"); exitWar(false); return; }
  requestAnimationFrame(updateWarLoop);
}
"""

updated = code[:start_idx] + new_war_code + code[end_idx:]
with open("index.html", "w") as f:
    f.write(updated)
print("War Action Upgrade Done!")
