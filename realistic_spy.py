with open("index.html", "r") as f:
    s = f.read()

old_spy = """    const killed = Math.min(c.army - 5, Math.floor(20 + Math.random() * 161));
    const mLost = Math.min(c.missiles, Math.floor(1 + Math.random() * 2));
    c.army = Math.max(5, c.army - Math.max(0, killed));
    c.missiles = Math.max(0, c.missiles - mLost);
    showNews(`🕵️ SPY SABOTAGE: Covert blast eliminated ${Math.max(0, killed)} troops & ${mLost} missile(s) in ${c.name}!`);"""

new_spy = """    const roll = Math.random();
    if (roll < 0.25) {
      const intelCash = Math.floor(250 + Math.random() * 400);
      treasury += intelCash;
      showNews(`🕵️ INTEL ONLY: Spy escaped safely from ${c.name} with secret files (+$${intelCash}), 0 casualties!`);
    } else {
      const killed = Math.min(c.army - 5, Math.floor(15 + Math.random() * 206));
      const mLost = Math.min(c.missiles, Math.floor(Math.random() * 3));
      c.army = Math.max(5, c.army - Math.max(0, killed));
      c.missiles = Math.max(0, c.missiles - mLost);
      showNews(`🕵️ SPY SABOTAGE: Blast eliminated ${Math.max(0, killed)} troops & ${mLost} missile(s) in ${c.name}!`);
    }"""

s = s.replace(old_spy, new_spy)
with open("index.html", "w") as f:
    f.write(s)
print("100% Realistic Spy Outcomes Updated! Starting Server on 8095...")
