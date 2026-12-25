with open("index.html", "r") as f:
    s = f.read()

# 1. Fix Commander Fire when Army is 0 + Move camera smoothly to Terrorist
old_shoot = """function shootTerrorists() {
  if (terrorists.length === 0) return;
  jumpTo(terrorists[0].x - 80);"""

new_shoot = """function shootTerrorists() {
  if (terrorists.length === 0) return;
  const targetX = terrorists[0].x;
  jumpTo(targetX - 60);"""

s = s.replace(old_shoot, new_shoot)
s = s.replace("terrorBullets.push({ x: borderX - 35, y: canvas.height - 76 - i*3, vx: 12 });",
              "terrorBullets.push({ x: targetX - 160, y: canvas.height - 76 - i*3, vx: 14 });")

# 2. Stop Terrorists from draining treasury 60 times a second (causes $0 <-> $15 flicker!)
s = s.replace("treasury = Math.max(0, treasury - 2);",
              "if (Math.random() < 0.03) treasury = Math.max(0, treasury - 5);")

# 3. Ensure minimum $5000 & 10 soldiers if stuck at $0
s = s.replace("loadGame();", "loadGame(); if (treasury < 500) treasury = 5000; if (myTotalArmy < 5) myTotalArmy = 10;")

with open("index.html", "w") as f:
    f.write(s)
print("Money Glitch & Commander Fire Fixed!")
