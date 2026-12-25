with open("index.html", "r") as f:
    s = f.read()

# 1. Pick a random non-allied, unconquered country as Terror Sponsor & show its name!
old_spawn = """  if (Math.random() < 0.0012 * timeSpeed && terrorists.length === 0) {
    for (let t = 0; t < 4; t++) terrorists.push({ x: borderX + 110 + t*25, hp: 100 });
    showNews('⚠️ ALERT: Terrorist Squad infiltrating Border!', true);
  }"""

new_spawn = """  if (Math.random() < 0.0012 * timeSpeed && terrorists.length === 0) {
    const foes = countries.filter(c => !c.conquered && !c.allied);
    const sponsor = foes.length > 0 ? foes[Math.floor(Math.random() * foes.length)] : countries[0];
    window.terrorSponsor = sponsor;
    for (let t = 0; t < 4; t++) terrorists.push({ x: borderX + 110 + t*25, hp: 100 });
    showNews(`🚨 INTEL: ${sponsor.name} sponsored a Terrorist Squad at your Border!`, true);
    pushWorldNews(`🚨 BREAKING: Intelligence confirms ${sponsor.name} funded border terrorists!`);
  }"""

s = s.replace(old_spawn, new_spawn)

# 2. Show Sponsor Country Name inside #threatBar + Direct 'Revenge Attack' Button!
old_ttext = """      document.getElementById('threatLocText').innerText = inside
        ? `🚨 INFILTRATION: ${terrorists.length} Terrorists ${getLocationName(terrorists[0].x)}!`
        : `⚠️ ${terrorists.length} Terrorists attacking Border!`;"""

new_ttext = """      const spName = window.terrorSponsor ? window.terrorSponsor.name : 'Unknown';
      document.getElementById('threatLocText').innerText = inside
        ? `🚨 ${spName.toUpperCase()} TERRORISTS ${getLocationName(terrorists[0].x)}!`
        : `⚠️ ${spName.toUpperCase()} sent ${terrorists.length} Terrorists!`;"""

s = s.replace(old_ttext, new_ttext)

s = s.replace('<button onclick="dispatchArmyToThreat()" style="background:#15803d; border-color:#4ade80; padding:3px 7px;">🪖 Send Army</button>',
              '<button onclick="dispatchArmyToThreat()" style="background:#15803d; border-color:#4ade80; padding:3px 7px;">🪖 Send Army</button><button onclick="revengeAttack()" style="background:#991b1b; border-color:#facc15; padding:3px 7px;">⚔️ Revenge</button>')

revenge_fn = """
function revengeAttack() {
  if (window.terrorSponsor && !window.terrorSponsor.conquered) {
    openAttackPrep(window.terrorSponsor.id);
  }
}
"""
s = s.replace("function locateThreat()", revenge_fn + "\nfunction locateThreat()")

with open("index.html", "w") as f:
    f.write(s)
print("Terrorist Sponsor Identification & Revenge Button Added! Starting Server on 8107...")
