with open("index.html", "r") as f:
    s = f.read()

mega5_js = """
// 1. LIVE STOCK MARKET & GOLD EXCHANGE
const stocks = [
  { id: 'defense', name: '🛡️ Astra Defense Corp', price: 120, owned: 0 },
  { id: 'tech',    name: '💻 Quantum Chips Ltd',  price: 250, owned: 0 },
  { id: 'solar',   name: '☀️ Surya Green Power',  price: 90,  owned: 0 },
  { id: 'gold',    name: '🪙 Sovereign Gold ETF', price: 400, owned: 0 }
];
setInterval(() => {
  stocks.forEach(st => {
    const chg = Math.floor((Math.random() - 0.48) * (st.price * 0.14));
    st.price = Math.max(25, st.price + chg);
  });
  if (document.getElementById('stockModal').style.display === 'block') openStockMarket();
}, 4000);

function openStockMarket() {
  document.getElementById('stockList').innerHTML = stocks.map(st => `
    <div class="nation-row">
      <div><b>${st.name}</b><br><small style="color:#94a3b8;">Price: <b style="color:#facc15;">$${st.price}</b> | Owned: <b style="color:#4ade80;">${st.owned}</b></small></div>
      <div style="display:flex; gap:5px;">
        <button onclick="buyStock('${st.id}')" style="border-color:#4ade80;">+ Buy 1</button>
        <button onclick="sellStock('${st.id}')" style="border-color:#ef4444;">- Sell 1</button>
      </div>
    </div>
  `).join('');
  if (document.getElementById('stockModal').style.display !== 'block') toggleModal('stockModal');
}
function buyStock(id) {
  const st = stocks.find(x => x.id === id);
  if (treasury < st.price) { alert("Funds kam hain!"); return; }
  treasury -= st.price; st.owned++; openStockMarket();
}
function sellStock(id) {
  const st = stocks.find(x => x.id === id);
  if (st.owned <= 0) return;
  treasury += st.price; st.owned--; openStockMarket();
}

// 2. SPACE AGENCY (MOON & MARS COLONIES)
let moonBase = false, marsColony = false;
function openSpaceAgency() {
  document.getElementById('spaceBody').innerHTML = `
    <div>🛰️ <b>Orbiting Satellites:</b> ${satellites} (Active Radar & Intel)</div>
    <div style="margin-top:8px; padding:8px; background:#1e293b; border-radius:6px;">
      <b>🌕 Moon Helium-3 Mining Base:</b> ${moonBase ? '<span style="color:#4ade80;">ACTIVE (+$45/sec Passive Income)</span>' : '<button onclick="buildSpaceBase(\\'moon\\')" style="border-color:#38bdf8;">🚀 Launch Moon Mission ($6000)</button>'}
    </div>
    <div style="margin-top:8px; padding:8px; background:#1e293b; border-radius:6px;">
      <b>🔴 Mars Stickman Colony:</b> ${marsColony ? '<span style="color:#4ade80;">ACTIVE (+$110/sec & +500 Pop!)</span>' : '<button onclick="buildSpaceBase(\\'mars\\')" style="border-color:#f97316;">🚀 Launch Mars Mission ($15000)</button>'}
    </div>
  `;
  if (document.getElementById('spaceModal').style.display !== 'block') toggleModal('spaceModal');
}
function buildSpaceBase(planet) {
  if (planet === 'moon' && treasury >= 6000) {
    treasury -= 6000; moonBase = true;
    pushWorldNews(`🌕 SPACE MILESTONE: ${document.getElementById('nationName').innerText} established a Moon Base!`);
    showNews('🌕 Moon Base Established! Helium-3 Mining Started!');
  } else if (planet === 'mars' && treasury >= 15000) {
    treasury -= 15000; marsColony = true; totalPopulation += 500;
    pushWorldNews(`🔴 HISTORIC: First Stickman Colony landed on MARS!`);
    showNews('🔴 Mars Colony Active! +500 Population & Massive Tech Boom!');
  } else { alert("Space Mission ke liye aur funds chahiye!"); }
  openSpaceAgency();
}

// 3. UNIVERSITY SCIENTIST RESEARCH TECH TREE
const techTree = [
  { id: 'laser', name: '⚡ Laser Tank Cannons', cost: 2500, done: false, desc: 'Tanks deal +50% damage in war' },
  { id: 'agri',  name: '🌾 Bio-Tech Super Farming', cost: 1800, done: false, desc: '2x Wheat & Economy Output' },
  { id: 'stealth', name: '✈️ 6th-Gen Stealth Jets', cost: 3500, done: false, desc: 'Fighter Jets have 2x HP & Speed' }
];
function openResearchLab() {
  document.getElementById('techBody').innerHTML = techTree.map(t => `
    <div class="nation-row">
      <div><b>${t.name}</b><br><small style="color:#94a3b8;">${t.desc}</small></div>
      ${t.done ? '<span style="color:#4ade80; font-weight:bold;">✅ RESEARCHED</span>' : `<button onclick="researchTech('${t.id}')" style="border-color:#c084fc;">🔬 Research ($${t.cost})</button>`}
    </div>
  `).join('');
  if (document.getElementById('techModal').style.display !== 'block') toggleModal('techModal');
}
function researchTech(id) {
  const t = techTree.find(x => x.id === id);
  if (treasury < t.cost) { alert("Research grant ke liye paisa kam hai!"); return; }
  treasury -= t.cost; t.done = true;
  showNews(`🎓 Scientist Breakthrough: ${t.name} Unlocked!`);
  openResearchLab();
}

// 4. CORRUPTION SCAM & SUPREME COURT ANTI-CORRUPTION RAID
let activeScam = null;
function conductCbiRaid() {
  if (!activeScam) return;
  const recovered = activeScam.amount + 600;
  treasury += recovered;
  jailedCount++;
  jumpTo(2220); // Focus on Supreme Court!
  showNews(`⚖️ SUPREME COURT VERDICT: Corrupt Officer Jailed! Recovered +$${recovered}!`);
  pushWorldNews(`⚖️ ANTI-CORRUPTION RAID: Central Bureau arrested corrupt official & recovered $${recovered}!`);
  activeScam = null;
  document.getElementById('scamBar').style.display = 'none';
}
"""

s = s.replace("function openWorldCup()", mega5_js + "\nfunction openWorldCup()")

# Hook Moon/Mars passive income, Bio-Tech farming & Corruption event into main update loop
old_clock_line = "  const ampm = hour >= 12 ? 'PM' : 'AM', h12 = hour % 12 || 12;"
hook_code = """  if (moonBase && Math.random() < 0.03 * timeSpeed) treasury += 25;
  if (marsColony && Math.random() < 0.03 * timeSpeed) treasury += 60;
  if (!activeScam && Math.random() < 0.00025 * timeSpeed) {
    activeScam = { amount: Math.floor(400 + Math.random() * 800) };
    treasury = Math.max(0, treasury - activeScam.amount);
    document.getElementById('scamText').innerText = `⚖️ SCAM ALERT: Corrupt Officer stole $${activeScam.amount}!`;
    document.getElementById('scamBar').style.display = 'flex';
  }
  const ampm = hour >= 12 ? 'PM' : 'AM', h12 = hour % 12 || 12;"""

s = s.replace(old_clock_line, hook_code)

with open("index.html", "w") as f:
    f.write(s)
print("Mega 5 Part 2 Applied!")
