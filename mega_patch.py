with open("index.html", "r") as f:
    s = f.read()

# 1. Fix Touch Scroll inside 190 Countries List!
s = s.replace("* { margin: 0; padding: 0; box-sizing: border-box; user-select: none; touch-action: none; }",
              "* { margin: 0; padding: 0; box-sizing: border-box; user-select: none; } canvas { touch-action: none; }")
s = s.replace("overflow-y: auto;", "overflow-y: auto !important; touch-action: pan-y !important; -webkit-overflow-scrolling: touch;")

# 2. Add Air Defense Shield button to Build Modal
s = s.replace('<button onclick="buyNavy()">🚢 +1 Ship ($1100)</button>',
              '<button onclick="buyAirDefense()">🛡️ Air Defense ($1500)</button>')

# 3. Make Wars Last Longer & Harder (3x Unit HP + Realistic Bullet Damage)
s = s.replace("hp: 70, maxHp: 70, speed: 1.7, range: 95, dmg: 12",
              "hp: 220, maxHp: 220, speed: 1.4, range: 95, dmg: 9")
s = s.replace("hp: 260, maxHp: 260, speed: 1.1, range: 170, dmg: 32",
              "hp: 850, maxHp: 850, speed: 0.9, range: 170, dmg: 24")
s = s.replace("hp: 150, maxHp: 150, speed: 4.0, range: 180, dmg: 36",
              "hp: 500, maxHp: 500, speed: 3.5, range: 180, dmg: 28")
s = s.replace("hp: 70, maxHp: 70, speed: 1.6, range: 90, dmg: 11",
              "hp: 240, maxHp: 240, speed: 1.3, range: 90, dmg: 10")
s = s.replace("hp: 250, maxHp: 250, speed: 1.1, range: 165, dmg: 30",
              "hp: 900, maxHp: 900, speed: 0.9, range: 165, dmg: 26")
s = s.replace("hp: 140, maxHp: 140, speed: 3.8, range: 175, dmg: 34",
              "hp: 520, maxHp: 520, speed: 3.4, range: 175, dmg: 28")

with open("index.html", "w") as f:
    f.write(s)
print("Part A Applied!")
