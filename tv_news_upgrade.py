with open("index.html", "r") as f:
    s = f.read()

# 1. Add Live Scrolling Global TV News Bar at the bottom-left / above controls + Satellite Radar Boost
tv_bar_html = """
<div id="globalTvBar" onclick="openTvStudio()" style="position:fixed; bottom:44px; left:8px; right:190px; background:rgba(15,23,42,0.94); border:1px solid #ef4444; border-radius:6px; padding:4px 10px; font-size:11px; z-index:35; display:flex; align-items:center; gap:8px; cursor:pointer; overflow:hidden; white-space:nowrap;">
  <span style="background:#dc2626; color:#fff; padding:1px 6px; border-radius:4px; font-weight:bold;">📺 LIVE TV</span>
  <span id="tvHeadline" style="color:#fde047; font-weight:bold;">Welcome to World News Network (WNN) — Global Markets & Borders Stable.</span>
</div>
"""
s = s.replace('<div id="controls">', tv_bar_html + '\n<div id="controls">')

# 2. Add Full TV News Studio Modal (Shows Past 10 World News & Market Prices!)
tv_modal_html = """
<div id="tvStudioModal" class="modal" style="z-index:78; border-color:#ef4444;">
  <div style="display:flex; justify-content:space-between; border-bottom:1px solid #dc2626; padding-bottom:5px;">
    <b style="color:#ef4444;">📺 WORLD NEWS NETWORK (WNN) — LIVE GLOBAL FEED</b>
    <span onclick="toggleModal('tvStudioModal')" style="color:#ef4444; font-weight:bold;">✖</span>
  </div>
  <div id="tvMarketBar" style="margin:6px 0; padding:6px; background:#1e293b; border-radius:6px; color:#4ade80; font-weight:bold;"></div>
  <div id="tvHistoryList" style="max-height:220px; overflow-y:auto; line-height:1.6;"></div>
</div>
"""
s = s.replace('<div id="worldModal" class="modal">', tv_modal_html + '\n<div id="worldModal" class="modal">')

# 3. Boost Satellite Utility (Increases Cyber Hack chance + Satellite Radar Beam on Terrorists)
s = s.replace("if (Math.random() < 0.68)", "if (Math.random() < Math.min(0.95, 0.68 + satellites * 0.12))")

sat_radar_code = """    if (satellites > 0 && tsx > -30 && tsx < canvas.width + 30) {
      ctx.strokeStyle = 'rgba(56, 189, 248, 0.35)'; ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.moveTo(tsx, 50); ctx.lineTo(tsx, groundY - 38); ctx.stroke();
    }"""
s = s.replace("ctx.fillText('⚠️ TERRORIST', tsx, groundY - 38);",
              "ctx.fillText(satellites > 0 ? '🛰️ LOCKED: TERRORIST' : '⚠️ TERRORIST', tsx, groundY - 38);\n" + sat_radar_code)

# 4. Dynamic 24x7 Global News Generator (Leaders, Economy, Inflation, Wars)
tv_js = """
const newsLog = ["🌐 Global Economy opens steady; Microchip & Steel demand rising."];
function pushWorldNews(headline) {
  newsLog.unshift(`[${document.getElementById('clock').innerText}] ${headline}`);
  if (newsLog.length > 15) newsLog.pop();
  const el = document.getElementById('tvHeadline');
  if (el) el.innerText = headline;
}
function openTvStudio() {
  document.getElementById('tvMarketBar').innerHTML = '📈 Live Commodity Rates: ' +
    Object.values(inventory).map(i => `${i.name.split(' ')[0]}: $${i.basePrice}`).join(' | ');
  document.getElementById('tvHistoryList').innerHTML = newsLog.map(n => `<div style="padding:4px 0; border-bottom:1px solid #1e293b;">${n}</div>`).join('');
  toggleModal('tvStudioModal');
}
function generateGlobalNews() {
  const c1 = countries[Math.floor(Math.random() * 40)];
  const c2 = countries[Math.floor(Math.random() * 40)];
  const r = Math.random();
  if (r < 0.25) {
    const keys = Object.keys(inventory);
    const k = keys[Math.floor(Math.random() * keys.length)];
    const surge = Math.floor(8 + Math.random() * 18);
    inventory[k].basePrice += surge;
    pushWorldNews(`📈 INFLATION ALERT: ${inventory[k].name.split(' ')[0]} price jumped +$${surge} (Now $${inventory[k].basePrice}) due to global shortage!`);
  } else if (r < 0.5) {
    pushWorldNews(`🤝 DIPLOMACY: Leaders of ${c1.name} & ${c2.name} met for a major Defense & Trade Summit!`);
  } else if (r < 0.75) {
    c1.army += 120;
    pushWorldNews(`🪖 MILITARY BUILDUP: ${c1.name} recruited 120 new troops and upgraded border defenses!`);
  } else {
    pushWorldNews(`🚀 TECH BOOST: ${c1.name}'s Semiconductor & Green Solar sector grew by 18% this quarter!`);
  }
}
setInterval(generateGlobalNews, 14000);
"""
s = s.replace("function recordViralClip()", tv_js + "\nfunction recordViralClip()")

with open("index.html", "w") as f:
    f.write(s)
print("24x7 TV News & Satellite Radar Added! Starting Server on 8092...")
