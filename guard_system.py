with open("index.html", "r") as f:
    s = f.read()

# 1. Add borderGuards variable & HUD Guard Control Button
s = s.replace("let myTotalArmy = 15, myTanks = 2, myJets = 2, myAirDef = 1; let terrorists = [];",
              "let myTotalArmy = 15, borderGuards = 6, myTanks = 2, myJets = 2, myAirDef = 1; let terrorists = [];")

s = s.replace('<div class="stat" id="popStat" style="color:#4ade80;">Pop: 500 | Army: 15/20</div>',
              '<div class="stat" id="popStat" style="color:#4ade80;">Pop: 500 | Army: 15/20</div><button onclick="setBorderGuards()" id="guardBtn" style="border-color:#38bdf8; color:#38bdf8; padding:3px 7px;">🛡️ Guard: 6/15</button>')

# 2. Add setBorderGuards() prompt & realistic firing check
guard_logic = """
function setBorderGuards() {
  const val = prompt(`Total Army: ${myTotalArmy} soldiers.\\nBorder par raksha (Guarding) ke liye kitne soldiers bhejne hain? (0 se ${myTotalArmy}):`, borderGuards);
  if (val !== null && !isNaN(val)) {
    borderGuards = Math.max(0, Math.min(myTotalArmy, parseInt(val)));
    showNews(`🛡️ Border Guard Force updated: ${borderGuards} Soldiers on Border!`);
    saveGame();
  }
}
"""
s = s.replace("function shootTerrorists() {", guard_logic + "\nfunction shootTerrorists() {")

old_shoot_fn = """function shootTerrorists() {
  if (terrorists.length === 0) return;
  const targetX = terrorists[0].x;
  jumpTo(targetX - 60);
  playBoom(320, 0.12);
  for (let i = 0; i < 3; i++) {
    terrorBullets.push({ x: targetX - 160, y: canvas.height - 76 - i*3, vx: 14 });
  }
}"""

new_shoot_fn = """function shootTerrorists() {
  if (terrorists.length === 0) return;
  if (borderGuards <= 0) {
    alert("⚠️ Border par koi soldier tainat nahi hai! Upar '🛡️ Guard' button dabakar border par army bhejo!");
    return;
  }
  const targetX = terrorists[0].x;
  jumpTo(borderX - 60);
  playBoom(320, 0.12);
  const shots = Math.min(4, borderGuards);
  for (let i = 0; i < shots; i++) {
    terrorBullets.push({ x: borderX - 35, y: canvas.height - 76 - i*3, vx: 14 });
  }
}"""
s = s.replace(old_shoot_fn, new_shoot_fn)

# 3. Ensure borderGuards never exceeds myTotalArmy & update Terrorist combat to kill borderGuards first
s = s.replace("if (myTotalArmy > 0 && Math.abs(tr.x - (borderX - 40)) < 65)",
              "if (borderGuards > 0 && Math.abs(tr.x - (borderX - 40)) < 65)")
s = s.replace("myTotalArmy = Math.max(0, myTotalArmy - 1);",
              "borderGuards = Math.max(0, borderGuards - 1); myTotalArmy = Math.max(0, myTotalArmy - 1);")

# 4. Draw exact number of deployed borderGuards on Border & update HUD button
s = s.replace("const visSol = Math.min(8, myTotalArmy);",
              "borderGuards = Math.min(borderGuards, myTotalArmy); const visSol = Math.min(10, borderGuards);")
s = s.replace("document.getElementById('popStat').innerText = `Pop: ${totalPopulation} | Army: ${myTotalArmy}/${getMaxArmy()}`;",
              "document.getElementById('popStat').innerText = `Pop: ${totalPopulation} | Army: ${myTotalArmy}/${getMaxArmy()}`; const gb = document.getElementById('guardBtn'); if(gb) gb.innerText = `🛡️ Guard: ${borderGuards}/${myTotalArmy}`;")

# 5. Save/Load borderGuards in localStorage
s = s.replace("myTotalArmy, myTanks,", "myTotalArmy, borderGuards, myTanks,")
s = s.replace("myTotalArmy = d.myTotalArmy ?? myTotalArmy;",
              "myTotalArmy = d.myTotalArmy ?? myTotalArmy; borderGuards = Math.min(myTotalArmy, d.borderGuards ?? Math.floor(myTotalArmy/2));")

with open("index.html", "w") as f:
    f.write(s)
print("Border Guard Allocation System Added! Starting Server on 8086...")
