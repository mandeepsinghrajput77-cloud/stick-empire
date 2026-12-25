with open("index.html", "r") as f:
    s = f.read()

old_spy = """    const killed = Math.floor(c.army * 0.25);
    c.army = Math.max(10, c.army - killed);
    c.missiles = Math.max(0, c.missiles - 3);
    showNews(`🕵️ SPY SABOTAGE: Agent destroyed ${killed} enemy troops & 3 missiles in ${c.name}!`);"""

new_spy = """    const killed = Math.min(c.army - 5, Math.floor(20 + Math.random() * 161));
    const mLost = Math.min(c.missiles, Math.floor(1 + Math.random() * 2));
    c.army = Math.max(5, c.army - Math.max(0, killed));
    c.missiles = Math.max(0, c.missiles - mLost);
    showNews(`🕵️ SPY SABOTAGE: Covert blast eliminated ${Math.max(0, killed)} troops & ${mLost} missile(s) in ${c.name}!`);"""

s = s.replace(old_spy, new_spy)
with open("index.html", "w") as f:
    f.write(s)
print("Realistic Spy Sabotage Updated! Starting Server on 8094...")
