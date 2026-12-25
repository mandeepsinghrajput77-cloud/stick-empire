with open("index.html", "r") as f:
    s = f.read()

# 1. Add AI Drone Swarm & Hypersonic Missile functions for War Screen
war_tech_fns = """
function deployDroneSwarm() {
  if (!activeWar || treasury < 450) { alert("AI Drone Swarm ke liye $450 chahiye!"); return; }
  treasury -= 450;
  for (let i = 0; i < 6; i++) {
    activeWar.yourActive.push({
      type: 'drone', x: 85 + i*12, y: 95 + (i%3)*18,
      hp: 90, maxHp: 90, speed: 4.8, range: 160, dmg: 16, cd: 0
    });
  }
  playBoom(480, 0.15);
}

function fireHypersonic() {
  if (!activeWar || treasury < 1100) { alert("Hypersonic Missile ke liye $1100 chahiye!"); return; }
  treasury -= 1100;
  activeWar.missiles.push({ x: 95, y: warCanvas.height - 135, vx: 18, vy: -3.2, side: 'you', hyper: true });
  playBoom(600, 0.2);
}
"""
s = s.replace("function fireWarMissile()", war_tech_fns + "\nfunction fireWarMissile()")

# 2. Render AI Drones in War Loop
old_jet_draw = """      } else {
        wCtx.beginPath(); wCtx.moveTo(u.x + dir*20, u.y); wCtx.lineTo(u.x - dir*15, u.y - 7); wCtx.lineTo(u.x - dir*15, u.y + 7); wCtx.fill();
      }"""
new_jet_draw = """      } else if (u.type === 'drone') {
        wCtx.fillStyle = '#38bdf8'; wCtx.fillRect(u.x - 7, u.y - 3, 14, 5);
        wCtx.fillStyle = '#facc15'; wCtx.fillRect(u.x - 9, u.y - 6, 18, 2);
      } else {
        wCtx.beginPath(); wCtx.moveTo(u.x + dir*20, u.y); wCtx.lineTo(u.x - dir*15, u.y - 7); wCtx.lineTo(u.x - dir*15, u.y + 7); wCtx.fill();
      }"""
s = s.replace(old_jet_draw, new_jet_draw)

# 3. Render Orbiting Space Satellites & Global Events (Oil Crisis / Green Boom) in Main World
old_sky = "ctx.fillStyle = isNight ? '#070b14' : (isEvening ? '#1e1b4b' : '#0f172a');\n  ctx.fillRect(0, 0, canvas.width, canvas.height);"
new_sky = """ctx.fillStyle = isNight ? '#070b14' : (isEvening ? '#1e1b4b' : '#0f172a');
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  for (let sat = 0; sat < satellites; sat++) {
    const sx = ((Date.now() * 0.04 + sat * 260) % (canvas.width + 100)) - 50;
    ctx.fillStyle = '#38bdf8'; ctx.fillRect(sx - 14, 48 + sat*14, 28, 4);
    ctx.fillStyle = '#facc15'; ctx.fillRect(sx - 4, 45 + sat*14, 8, 10);
    if (Math.random() < 0.02 * timeSpeed) treasury += 12;
  }
  if (Math.random() < 0.0003 * timeSpeed) {
    const isGreenBoom = Math.random() < 0.5;
    inventory.chips.basePrice = isGreenBoom ? 95 : 65;
    inventory.oil.basePrice = isGreenBoom ? 30 : 85;
    showNews(isGreenBoom ? '☀️ GLOBAL GREEN TECH BOOM: Microchip Prices Soared!' : '🛢️ GLOBAL OIL CRISIS: Crude Oil Prices Skyrocketed!', !isGreenBoom);
  }"""
s = s.replace(old_sky, new_sky)

with open("index.html", "w") as f:
    f.write(s)
print("Future Part 3 Applied! Starting Server on 8091...")
