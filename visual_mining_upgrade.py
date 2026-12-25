with open("index.html", "r") as f:
    s = f.read()

# 1. Add Mountain Mine building to Home Territory
s = s.replace("{ territory: 'home', name: 'Village Huts',",
              "{ territory: 'home', name: 'Mountain Gold Mine', x: 1120, w: 135, h: 65, color: '#78350f', type: 'mine' },\n  { territory: 'home', name: 'Village Huts',")

# 2. Upgrade drawStickman() to render Helmets, Police Caps, Miner Hardhats & Bandanas!
old_stick = """function drawStickman(wx, y, color, phase, hasGun = false) {
  const sx = wx - cameraX;
  if (sx < -30 || sx > canvas.width + 30) return;
  ctx.strokeStyle = color; ctx.lineWidth = 2.2;
  const swing = Math.sin(phase) * 6;
  ctx.beginPath(); ctx.arc(sx, y - 24, 4.5, 0, Math.PI * 2); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(sx, y - 19); ctx.lineTo(sx, y - 9); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(sx, y - 9); ctx.lineTo(sx - swing, y); ctx.moveTo(sx, y - 9); ctx.lineTo(sx + swing, y); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(sx, y - 17); ctx.lineTo(sx + (hasGun ? 8 : swing), y - 13); ctx.stroke();
  if (hasGun) { ctx.strokeStyle = '#cbd5e1'; ctx.beginPath(); ctx.moveTo(sx + 4, y - 14); ctx.lineTo(sx + 14, y - 14); ctx.stroke(); }
}"""

new_stick = """function drawStickman(wx, y, color, phase, hasGun = false, gear = '') {
  const sx = wx - cameraX;
  if (sx < -30 || sx > canvas.width + 30) return;
  ctx.strokeStyle = color; ctx.lineWidth = 2.2;
  const swing = Math.sin(phase) * 6;
  ctx.beginPath(); ctx.arc(sx, y - 24, 4.5, 0, Math.PI * 2); ctx.stroke();
  // Role Uniforms & Headgear
  if (gear === 'army') {
    ctx.fillStyle = '#15803d'; ctx.beginPath(); ctx.arc(sx, y - 25, 5.2, Math.PI, 0); ctx.fill();
  } else if (gear === 'police') {
    ctx.fillStyle = '#2563eb'; ctx.fillRect(sx - 5, y - 30, 10, 3);
  } else if (gear === 'miner') {
    ctx.fillStyle = '#facc15'; ctx.beginPath(); ctx.arc(sx, y - 25, 5, Math.PI, 0); ctx.fill();
  } else if (gear === 'terror') {
    ctx.fillStyle = '#ef4444'; ctx.fillRect(sx - 5, y - 26, 10, 2.5);
  }
  ctx.beginPath(); ctx.moveTo(sx, y - 19); ctx.lineTo(sx, y - 9); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(sx, y - 9); ctx.lineTo(sx - swing, y); ctx.moveTo(sx, y - 9); ctx.lineTo(sx + swing, y); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(sx, y - 17); ctx.lineTo(sx + (hasGun ? 8 : swing), y - 13); ctx.stroke();
  if (hasGun) { ctx.strokeStyle = '#cbd5e1'; ctx.beginPath(); ctx.moveTo(sx + 4, y - 14); ctx.lineTo(sx + 14, y - 14); ctx.stroke(); }
}"""
s = s.replace(old_stick, new_stick)

# Tag Soldiers, Police & Terrorists with their new Uniform Gear
s = s.replace("drawStickman(borderX - 35 - i * 18, groundY, '#38bdf8', Date.now() * 0.006, true);",
              "drawStickman(borderX - 35 - i * 18, groundY, '#38bdf8', Date.now() * 0.006, true, 'army');")
s = s.replace("drawStickman(policeCar.x - 15 - c*14, groundY, '#60a5fa', Date.now()*0.008 + c, true);",
              "drawStickman(policeCar.x - 15 - c*14, groundY, '#60a5fa', Date.now()*0.008 + c, true, 'police');")
s = s.replace("drawStickman(tr.x, groundY, '#ef4444', Date.now()*0.012, true);",
              "drawStickman(tr.x, groundY, '#ef4444', Date.now()*0.012, true, 'terror');")

# 3. Custom Building Icons (Bank '$', Hospital '+', Mine Tunnel & Pickaxe Miners) + Auto-Housing + Police Siren
old_b_loop = """    ctx.fillStyle = b.color; ctx.fillRect(sx - b.w/2, groundY - b.h, b.w, b.h);
    if (b.type === 'industry' && b.product && isWork && Math.random() < 0.015 * timeSpeed) inventory[b.product].qty += 1;
    ctx.fillStyle = '#fff'; ctx.font = 'bold 10px sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(b.name, sx, groundY - b.h - 6);"""

new_b_loop = """    ctx.fillStyle = b.color; ctx.fillRect(sx - b.w/2, groundY - b.h, b.w, b.h);
    if (b.name.includes('Bank')) {
      ctx.fillStyle = '#facc15'; ctx.font = 'bold 24px sans-serif'; ctx.textAlign = 'center';
      ctx.fillText('$', sx, groundY - b.h/2 + 8);
    } else if (b.name.includes('Hospital')) {
      ctx.fillStyle = '#fff'; ctx.fillRect(sx - 12, groundY - b.h/2 - 12, 24, 24);
      ctx.fillStyle = '#ef4444'; ctx.fillRect(sx - 3, groundY - b.h/2 - 9, 6, 18); ctx.fillRect(sx - 9, groundY - b.h/2 - 3, 18, 6);
    } else if (b.type === 'mine') {
      ctx.fillStyle = '#1c1917'; ctx.beginPath(); ctx.arc(sx, groundY, 22, Math.PI, 0); ctx.fill();
      if (isWork) {
        drawStickman(sx - 32, groundY, '#facc15', Date.now()*0.02, false, 'miner');
        if (Math.random() < 0.025 * timeSpeed) treasury += 18;
      }
    }
    if (b.type === 'industry' && b.product && isWork && Math.random() < 0.015 * timeSpeed) inventory[b.product].qty += 1;
    ctx.fillStyle = '#fff'; ctx.font = 'bold 10px sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(b.name, sx, groundY - b.h - 6);"""
s = s.replace(old_b_loop, new_b_loop)

# 4. Citizens Automatically Build New Houses as Population Grows + Police Siren Sound
auto_house_code = """  // Citizens Automatically Build New Houses as Population Grows!
  const currentHouses = buildings.filter(b => (b.territory || 'home') === activeTerritory && b.type === 'home').length;
  const neededHouses = Math.floor(totalPopulation / 250);
  if (neededHouses > currentHouses && currentHouses < 18) {
    const newX = 1350 + currentHouses * 135;
    buildings.push({ territory: activeTerritory, name: 'Citizen Home #' + (currentHouses + 1), x: newX, w: 75, h: 55, color: '#3b82f6', type: 'home' });
    showNews(`🏘️ Population grew! Citizens built a new House at ${Math.floor(newX)}px!`);
  }
  // Police Siren Audio when chasing Criminals or Terrorists
  if ((criminals.length > 0 || terrorists.length > 0) && Math.floor(Date.now() / 400) % 2 === 0 && Math.random() < 0.06) {
    playBoom(780, 0.14);
  }
  const ampm = hour >= 12 ? 'PM' : 'AM', h12 = hour % 12 || 12;"""

s = s.replace("  const ampm = hour >= 12 ? 'PM' : 'AM', h12 = hour % 12 || 12;", auto_house_code)

with open("index.html", "w") as f:
    f.write(s)
print("Visual Uniforms, Bank/Hospital Icons, Mountain Mine & Auto-Housing Added! Server on 8108...")
