with open("index.html", "r") as f:
    s = f.read()

# 1. Replace flat sky with Dynamic Day/Sunset/Night Gradient, Twinkling Stars, Sun, Moon & Drifting Clouds
old_sky_block = """  ctx.fillStyle = isNight ? '#070b14' : (isEvening ? '#1e1b4b' : '#0f172a');
  ctx.fillRect(0, 0, canvas.width, canvas.height);"""

new_sky_block = """  // Dynamic Day / Sunset / Night Sky Gradient
  const skyGrad = ctx.createLinearGradient(0, 0, 0, canvas.height - 60);
  if (isNight) {
    skyGrad.addColorStop(0, '#03050a'); skyGrad.addColorStop(1, '#0f172a');
  } else if (isEvening || hour < 8) {
    skyGrad.addColorStop(0, '#1e1b4b'); skyGrad.addColorStop(0.6, '#7c2d12'); skyGrad.addColorStop(1, '#ea580c');
  } else {
    skyGrad.addColorStop(0, '#0284c7'); skyGrad.addColorStop(1, '#38bdf8');
  }
  ctx.fillStyle = skyGrad;
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  // Twinkling Stars at Night
  if (isNight) {
    for (let st = 0; st < 45; st++) {
      const sx = (st * 197 + 40) % canvas.width;
      const sy = (st * 89 + 35) % (canvas.height * 0.52);
      const blink = 0.4 + 0.6 * Math.abs(Math.sin(Date.now() * 0.002 + st));
      ctx.fillStyle = `rgba(255, 255, 255, ${blink})`;
      ctx.fillRect(sx, sy, (st % 3 === 0 ? 2.5 : 1.5), (st % 3 === 0 ? 2.5 : 1.5));
    }
  }

  // Sun (Day/Sunset) or Glowing Crescent Moon (Night)
  const celX = canvas.width * 0.82, celY = 92;
  if (isNight) {
    ctx.fillStyle = '#fef08a';
    ctx.beginPath(); ctx.arc(celX, celY, 20, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#070b14';
    ctx.beginPath(); ctx.arc(celX + 8, celY - 5, 17, 0, Math.PI * 2); ctx.fill();
  } else {
    ctx.fillStyle = 'rgba(253, 224, 71, 0.25)';
    ctx.beginPath(); ctx.arc(celX, celY, 34, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#fde047';
    ctx.beginPath(); ctx.arc(celX, celY, 22, 0, Math.PI * 2); ctx.fill();
  }

  // Drifting Fluffy Clouds (Bright White in Day, Sunset Orange in Evening, Dark Slate at Night)
  ctx.fillStyle = isNight ? 'rgba(30, 41, 59, 0.55)' : (isEvening ? 'rgba(251, 146, 60, 0.45)' : 'rgba(255, 255, 255, 0.65)');
  for (let cl = 0; cl < 6; cl++) {
    const cx = ((cl * 310 + Date.now() * 0.015) % (canvas.width + 220)) - 110;
    const cy = 75 + (cl % 3) * 28;
    ctx.beginPath();
    ctx.arc(cx, cy, 20, 0, Math.PI * 2);
    ctx.arc(cx + 18, cy - 6, 24, 0, Math.PI * 2);
    ctx.arc(cx + 38, cy, 19, 0, Math.PI * 2);
    ctx.fill();
  }"""

s = s.replace(old_sky_block, new_sky_block)

# 2. Move 'OCCUPIED TERRITORY' label slightly lower (y=88) so it never hides behind top HUD buttons
s = s.replace("ctx.fillText(`OCCUPIED TERRITORY: ${activeTerritory.toUpperCase()}`, 14, 58);",
              "ctx.fillText(`🚩 OCCUPIED TERRITORY: ${activeTerritory.toUpperCase()}`, 14, 88);")

with open("index.html", "w") as f:
    f.write(s)
print("Dynamic Sky, Sun, Moon, Stars & Clouds Added! Starting Server on 8099...")
