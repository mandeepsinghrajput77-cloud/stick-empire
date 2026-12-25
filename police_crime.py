with open("index.html", "r") as f:
    s = f.read()

# 1. Add Police Station building & Police/Criminal state variables
s = s.replace("{ name: 'City Hospital',        x: 2700, w: 140, h: 80, color: '#0284c7', type: 'work' },",
              "{ name: 'City Hospital',        x: 2700, w: 140, h: 80, color: '#0284c7', type: 'work' },\n  { name: 'Police Station',       x: 2520, w: 120, h: 75, color: '#1d4ed8', type: 'police' },")

s = s.replace("let myTotalArmy = 15, borderGuards = 6, myTanks = 2, myJets = 2, myAirDef = 1; let terrorists = [];",
              "let myTotalArmy = 15, borderGuards = 6, myTanks = 2, myJets = 2, myAirDef = 1, policeCount = 3; let terrorists = [], criminals = []; let policeCar = { x: 2520, dir: 1 };")

# 2. Add Recruit Police button in Build & Army Modal
s = s.replace('<button onclick="hireSoldiersBatch()">🪖 +5 Army ($250)</button>',
              '<button onclick="hireSoldiersBatch()">🪖 +5 Army ($250)</button>\n    <button onclick="hirePolice()">🚓 +2 Police ($200)</button>')

police_fn = """
function hirePolice() {
  if (treasury < 200) { alert("Treasury mein paisa kam hai!"); return; }
  treasury -= 200; policeCount += 2;
  showNews(`🚓 Police Force Upgraded! Total Officers: ${policeCount}`);
  saveGame();
}
"""
s = s.replace("function hireSoldiersBatch()", police_fn + "\nfunction hireSoldiersBatch()")

# 3. Police Car Patrol, Criminal Robbery Events & Police vs Criminal Gunfight
old_loop_hook = "const ampm = hour >= 12 ? 'PM' : 'AM', h12 = hour % 12 || 12;"
police_loop_code = """// Police Car with Flashing Red/Blue Siren
  if (policeCount > 0) {
    const targetP = criminals.length > 0 ? criminals[0].x : null;
    if (targetP !== null) {
      policeCar.dir = Math.sign(targetP - policeCar.x) || 1;
      if (Math.abs(targetP - policeCar.x) > 45) policeCar.x += policeCar.dir * 3.8 * timeSpeed;
    } else {
      policeCar.x += policeCar.dir * 2.2 * timeSpeed;
      if (policeCar.x > 3300) policeCar.dir = -1; if (policeCar.x < 1400) policeCar.dir = 1;
    }
    const px = policeCar.x - cameraX;
    if (px > -60 && px < canvas.width + 60) {
      ctx.fillStyle = '#1e3a8a'; ctx.fillRect(px - 22, groundY + 13, 44, 14);
      ctx.fillStyle = Math.floor(Date.now()/150)%2===0 ? '#ef4444' : '#38bdf8';
      ctx.fillRect(px - 6, groundY + 9, 12, 4); // Flashing Siren!
      ctx.fillStyle = '#000'; ctx.beginPath(); ctx.arc(px - 13, groundY + 28, 4.5, 0, Math.PI*2); ctx.fill();
      ctx.beginPath(); ctx.arc(px + 13, groundY + 28, 4.5, 0, Math.PI*2); ctx.fill();
    }
    // Draw Patrol Police Officers near Police Car / Station
    const visCop = Math.min(4, policeCount);
    for (let c = 0; c < visCop; c++) {
      drawStickman(policeCar.x - 15 - c*14, groundY, '#60a5fa', Date.now()*0.008 + c, true);
    }
  }

  // Random City Criminals (Bank / Market Robbery)
  if (Math.random() < 0.0014 * timeSpeed && criminals.length === 0) {
    const robX = Math.random() < 0.5 ? 2350 : 2850; // Bank or Market
    for (let k = 0; k < 2; k++) criminals.push({ x: robX + k*25, hp: 90, dir: 1 });
    showNews('🚨 CRIME ALERT: Armed Criminals robbing Central Bank!', true);
  }
  for (let i = criminals.length - 1; i >= 0; i--) {
    const cr = criminals[i];
    cr.x += Math.sin(Date.now()*0.004 + i) * 0.8 * timeSpeed;
    drawStickman(cr.x, groundY, '#c084fc', Date.now()*0.015, true); // Purple/Black Gangster
    if (policeCount > 0 && Math.abs(cr.x - policeCar.x) < 75) {
      // Police Encounter Gunfight!
      cr.hp -= (0.9 + policeCount * 0.25) * timeSpeed;
      const sx = cr.x - cameraX;
      ctx.fillStyle = '#fde047'; ctx.fillRect(sx - 12, groundY - 16, 10, 3);
      if (Math.random() < 0.004 * timeSpeed) {
        policeCount = Math.max(0, policeCount - 1);
        showNews('👮 A Police Officer was injured in Criminal Encounter!', true);
      }
      if (cr.hp <= 0) {
        criminals.splice(i, 1); treasury += 180;
        showNews('🚓 Criminal Arrested / Neutralized by Police! +$180 Reward');
      }
    } else if (Math.random() < 0.025 * timeSpeed) {
      treasury = Math.max(0, treasury - 8); // Criminals stealing cash if no police!
    }
  }

  const ampm = hour >= 12 ? 'PM' : 'AM', h12 = hour % 12 || 12;"""

s = s.replace(old_loop_hook, police_loop_code)

# 4. Save/Load policeCount
s = s.replace("borderGuards, myTanks,", "borderGuards, policeCount, myTanks,")
s = s.replace("myTotalArmy = d.myTotalArmy ?? myTotalArmy;",
              "myTotalArmy = d.myTotalArmy ?? myTotalArmy; policeCount = d.policeCount ?? 3;")

with open("index.html", "w") as f:
    f.write(s)
print("Police & Crime System Added! Starting Server on 8087...")
