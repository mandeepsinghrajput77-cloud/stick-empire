with open("index.html", "r") as f:
    s = f.read()

# 1. Add Disaster Alert Bar & Rescue Helicopter Dispatch Button
disaster_bar = """
<div id="disasterBar" style="display:none; position:fixed; top:72px; left:50%; transform:translateX(-50%); background:rgba(3,105,161,0.96); border:2px solid #38bdf8; padding:5px 12px; border-radius:9px; z-index:48; font-size:11px; font-weight:bold; align-items:center; gap:8px;">
  <span id="disasterText">🌊 FLOOD ALERT! Citizens stranded!</span>
  <button onclick="dispatchRescueChopper()" style="background:#15803d; border-color:#4ade80; padding:4px 9px;">🚁 Send Rescue Chopper</button>
</div>
"""
s = s.replace('<div id="newsTicker"></div>', '<div id="newsTicker"></div>' + disaster_bar)

# 2. Add Test Disaster button inside Build Modal
s = s.replace('<button onclick="recruitSpy()">🕵️ Spy Agent ($800)</button>',
              '<button onclick="recruitSpy()">🕵️ Spy Agent ($800)</button><button onclick="triggerDisaster()" style="border-color:#38bdf8;">🌪️ Test Rescue</button>')

# 3. Disaster & Rescue Chopper Logic
disaster_js = """
let activeDisaster = null, rescueChopper = null;
function triggerDisaster() {
  if (activeDisaster) return;
  const isFlood = Math.random() < 0.55;
  const locX = isFlood ? 750 : 2150;
  activeDisaster = {
    type: isFlood ? 'FLOOD' : 'EARTHQUAKE',
    x: locX,
    victims: [ { x: locX - 35, rescued: false }, { x: locX + 10, rescued: false }, { x: locX + 45, rescued: false } ],
    timer: 1800
  };
  jumpTo(locX);
  const msg = isFlood ? '🌊 FLASH FLOOD near Village Farm! Send Rescue Chopper!' : '🌋 EARTHQUAKE hit Central City! Citizens need Airlift!';
  showNews(msg, true);
  pushWorldNews('🚨 DISASTER: ' + msg);
}

function dispatchRescueChopper() {
  if (!activeDisaster) return;
  const target = activeDisaster.victims.find(v => !v.rescued);
  if (!target) return;
  rescueChopper = { x: activeDisaster.x - 250, y: 75, targetX: target.x, ropeLen: 0, state: 'fly' };
  jumpTo(activeDisaster.x);
  showNews('🚁 Army Rescue Helicopter & NDRF Team dispatched!');
}
"""
s = s.replace("function openWorldCup()", disaster_js + "\nfunction openWorldCup()")

# 4. Render Flood Water, Quake Shake, Stranded Citizens & Animated Rescue Helicopter in Main Loop
old_hud_line = "  const ampm = hour >= 12 ? 'PM' : 'AM', h12 = hour % 12 || 12;"
disaster_loop = """  // Natural Disaster & Helicopter Rescue Simulation
  if (!activeDisaster && Math.random() < 0.00035 * timeSpeed) triggerDisaster();
  const dBar = document.getElementById('disasterBar');
  if (activeDisaster) {
    dBar.style.display = 'flex';
    document.getElementById('disasterText').innerText = `${activeDisaster.type === 'FLOOD' ? '🌊 FLASH FLOOD' : '🌋 EARTHQUAKE'} (${activeDisaster.victims.filter(v=>!v.rescued).length} Trapped)!`;
    const dsx = activeDisaster.x - cameraX;
    if (activeDisaster.type === 'FLOOD') {
      ctx.fillStyle = 'rgba(2, 132, 199, 0.55)';
      ctx.fillRect(dsx - 160, groundY - 14, 320, 24);
    } else if (Math.random() < 0.35) {
      ctx.fillStyle = 'rgba(239, 68, 68, 0.12)'; ctx.fillRect(0, 0, canvas.width, canvas.height);
    }
    activeDisaster.victims.forEach(v => {
      if (v.rescued) return;
      drawStickman(v.x, groundY - (activeDisaster.type==='FLOOD'?6:0), '#fde047', Date.now()*0.02);
      const vsx = v.x - cameraX;
      if (vsx > -20 && vsx < canvas.width + 20) {
        ctx.fillStyle = '#fde047'; ctx.font = 'bold 9px sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('🆘 HELP!', vsx, groundY - 36);
      }
    });
    if (rescueChopper) {
      const nextV = activeDisaster.victims.find(v => !v.rescued);
      if (!nextV) {
        rescueChopper = null; activeDisaster = null; treasury += 500;
        showNews('🚁 ALL CITIZENS RESCUED! Hero Bonus +$500!');
      } else {
        rescueChopper.targetX = nextV.x;
        const dx = rescueChopper.targetX - rescueChopper.x;
        if (Math.abs(dx) > 6) {
          rescueChopper.x += Math.sign(dx) * 3.8 * timeSpeed;
        } else {
          rescueChopper.ropeLen += 2.5 * timeSpeed;
          if (rescueChopper.ropeLen >= groundY - rescueChopper.y - 15) {
            nextV.rescued = true; rescueChopper.ropeLen = 0; treasury += 150;
          }
        }
        const csx = rescueChopper.x - cameraX;
        if (csx > -60 && csx < canvas.width + 60) {
          // Helicopter Body & Spinning Rotor
          ctx.fillStyle = '#22c55e'; ctx.fillRect(csx - 22, rescueChopper.y - 8, 44, 14);
          ctx.fillRect(csx - 36, rescueChopper.y - 4, 16, 5);
          ctx.strokeStyle = '#fff'; ctx.lineWidth = 2;
          const blade = Math.sin(Date.now()*0.05) * 32;
          ctx.beginPath(); ctx.moveTo(csx - blade, rescueChopper.y - 12); ctx.lineTo(csx + blade, rescueChopper.y - 12); ctx.stroke();
          if (rescueChopper.ropeLen > 0) {
            ctx.strokeStyle = '#facc15';
            ctx.beginPath(); ctx.moveTo(csx, rescueChopper.y + 6); ctx.lineTo(csx, rescueChopper.y + 6 + rescueChopper.ropeLen); ctx.stroke();
          }
        }
      }
    }
  } else {
    dBar.style.display = 'none';
  }
  const ampm = hour >= 12 ? 'PM' : 'AM', h12 = hour % 12 || 12;"""

s = s.replace(old_hud_line, disaster_loop)

with open("index.html", "w") as f:
    f.write(s)
print("Natural Disasters & Helicopter Rescue Added! Starting Server on 8096...")
