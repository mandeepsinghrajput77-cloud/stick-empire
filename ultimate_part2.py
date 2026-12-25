with open("index.html", "r") as f:
    s = f.read()

ultimate_js = """
// 1. NUCLEAR SILO & DETERRENCE + WAR NUKE STRIKE
let nukes = 0, spies = 1;
function buildNuke() {
  if (treasury < 4000) { alert("Nuclear Silo ke liye $4000 chahiye!"); return; }
  treasury -= 4000; nukes++;
  pushWorldNews(`☢️ NUCLEAR POWER: ${document.getElementById('nationName').innerText} tested a Thermonuclear Warhead! (Nukes: ${nukes})`);
  showNews(`☢️ Nuclear Warhead Built! Weak nations now fear attacking you!`);
  saveGame();
}

function fireNukeWar() {
  if (!activeWar) return;
  if (nukes <= 0) { alert("Aapke paas koi Nuclear Bomb nahi hai! Build menu se Nuclear Silo banao."); return; }
  if (!confirm("⚠️ WARNING: Nuclear Strike se dushman ki poori sena aur shehar tabah ho jayega! Launch karein?")) return;
  nukes--;
  const W = warCanvas.width, ground = warCanvas.height - 65;
  spawnBoom(W - 180, ground - 40, 140);
  shakeTime = 35;
  playBoom(55, 0.9);
  activeWar.enemyReserve.sol = 0; activeWar.enemyReserve.tank = 0; activeWar.enemyReserve.jet = 0;
  activeWar.enemyActive.length = 0;
  spawnDmg(W - 220, ground - 90, '☢️ THERMONUCLEAR ANNIHILATION!', '#facc15');
  pushWorldNews(`☢️ BREAKING: ${document.getElementById('nationName').innerText} dropped a Nuclear Bomb on ${activeWar.country.name}!`);
}

// 2. MILITARY ALLIANCES (Allied Countries send Tanks & Jets to help you in War!)
function formAlliance(id) {
  const c = countries.find(x => x.id === id);
  if (!c) return;
  if (c.allied) { alert(`${c.name} pehle se aapka Military Ally hai!`); return; }
  if (treasury < 1000) { alert("Alliance Treaty ke liye $1000 diplomatic gift chahiye!"); return; }
  treasury -= 1000;
  c.allied = true;
  pushWorldNews(`🛡️ MILITARY PACT: ${document.getElementById('nationName').innerText} & ${c.name} signed a Mutual Defense Alliance!`);
  showNews(`🛡️ ${c.name} is now your Ally! They will send backup troops in your wars!`);
  renderWorldList();
}

// 3. SECRET INTELLIGENCE AGENCY & UNDERCOVER SPIES
function recruitSpy() {
  if (treasury < 800) { alert("Spy Agent training ke liye $800 chahiye!"); return; }
  treasury -= 800; spies++;
  showNews(`🕵️ Secret Intelligence Agent Recruited! (Active Spies: ${spies})`);
}

function sendSpyMission(id) {
  const c = countries.find(x => x.id === id);
  if (!c) return;
  if (spies <= 0) { alert("Aapke paas koi Spy Agent nahi hai! Build menu se recruit karo."); return; }
  if (Math.random() < 0.75) {
    const killed = Math.floor(c.army * 0.25);
    c.army = Math.max(10, c.army - killed);
    c.missiles = Math.max(0, c.missiles - 3);
    showNews(`🕵️ SPY SABOTAGE: Agent destroyed ${killed} enemy troops & 3 missiles in ${c.name}!`);
    pushWorldNews(`🕵️ INTEL LEAK: Mysterious explosions hit military bases in ${c.name}!`);
  } else {
    spies--;
    showNews(`🚨 Spy Caught in ${c.name}! Agent lost!`, true);
  }
  renderWorldList();
}

// 4. 190-NATION STICKMAN WORLD CUP / OLYMPICS TOURNAMENT
function openWorldCup() {
  if (treasury < 600) { alert("World Cup Team bhejne ke liye $600 chahiye!"); return; }
  treasury -= 600;
  const myName = document.getElementById('nationName').innerText;
  const rivals = [countries[0].name, countries[1].name, countries[4].name, countries[6].name];
  const winChance = 0.35 + Math.min(0.4, totalPopulation / 5000);
  if (Math.random() < winChance) {
    treasury += 3500;
    totalPopulation += 120;
    showNews(`🏆 CHAMPIONS! ${myName} won the 190-Nation Stickman World Cup! +$3500 & +120 Pop!`);
    pushWorldNews(`🏆 WORLD CUP FINAL: ${myName} defeated ${rivals[Math.floor(Math.random()*rivals.length)]} to lift the Trophy!`);
  } else {
    const champ = rivals[Math.floor(Math.random()*rivals.length)];
    showNews(`🥈 Semi-Final Exit! ${champ} won the World Cup this season.`, true);
    pushWorldNews(`🏆 WORLD CUP FINAL: ${champ} crowned World Champions!`);
  }
}
"""

s = s.replace("function launchSatellite()", ultimate_js + "\nfunction launchSatellite()")

# Show [ALLY] badge in 190 Countries list
s = s.replace("${c.conquered ? '<span style=\"color:#c084fc;\">[ANNEXED]</span>' : ''}",
              "${c.conquered ? '<span style=\"color:#c084fc;\">[ANNEXED]</span>' : (c.allied ? '<span style=\"color:#38bdf8;\">[ALLY]</span>' : '')}")

# Allied Backup Troops automatically join your War!
old_war_init = "yourReserve: { sol: s, tank: t, jet: j },"
new_war_init = """yourReserve: {
      sol: s + countries.filter(x => x.allied).length * 15,
      tank: t + countries.filter(x => x.allied).length * 1,
      jet: j + countries.filter(x => x.allied).length * 1
    },"""
s = s.replace(old_war_init, new_war_init)

# Nuclear Deterrence: Enemy nations won't randomly invade if you have Nukes!
s = s.replace("if (!activeWar && Math.random() < 0.00025 * timeSpeed)",
              "if (!activeWar && nukes === 0 && Math.random() < 0.00025 * timeSpeed)")

with open("index.html", "w") as f:
    f.write(s)
print("Ultimate Part 2 Applied! Starting Server on 8093...")
