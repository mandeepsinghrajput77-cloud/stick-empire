with open("index.html", "r") as f:
    code = f.read()

old_block = """  const groundY = canvas.height - 60, borderScreenX = borderX - cameraX;
  ctx.fillStyle = '#15803d'; ctx.fillRect(0, groundY, Math.max(0, borderScreenX + 80), 10);
  ctx.fillStyle = '#1e293b'; ctx.fillRect(0, groundY + 10, Math.max(0, borderScreenX + 80), 50);"""

new_block = """  ctx.fillStyle = isNight ? '#111827' : '#1e293b';
  for (let m = -1; m < 10; m++) {
    const mx = m * 350 - (cameraX * 0.25) % 350;
    ctx.beginPath(); ctx.moveTo(mx, canvas.height - 60); ctx.lineTo(mx + 175, canvas.height - 205); ctx.lineTo(mx + 350, canvas.height - 60); ctx.fill();
  }
  const groundY = canvas.height - 60, borderScreenX = borderX - cameraX;
  ctx.fillStyle = '#15803d'; ctx.fillRect(0, groundY, Math.max(0, borderScreenX + 80), 10);
  ctx.fillStyle = '#1e293b'; ctx.fillRect(0, groundY + 10, Math.max(0, borderScreenX + 80), 50);
  ctx.strokeStyle = '#94a3b8'; ctx.lineWidth = 2; ctx.setLineDash([24, 20]);
  ctx.beginPath(); ctx.moveTo(-(cameraX % 44), groundY + 32); ctx.lineTo(canvas.width, groundY + 32); ctx.stroke(); ctx.setLineDash([]);
  for (let lx = 150; lx < borderX; lx += 320) {
    const sx = lx - cameraX; if (sx < -20 || sx > canvas.width + 20) continue;
    ctx.strokeStyle = '#64748b'; ctx.beginPath(); ctx.moveTo(sx, groundY); ctx.lineTo(sx, groundY - 60); ctx.lineTo(sx + 10, groundY - 60); ctx.stroke();
    if (isNight) { ctx.fillStyle = 'rgba(254, 240, 138, 0.16)'; ctx.beginPath(); ctx.moveTo(sx + 10, groundY - 60); ctx.lineTo(sx - 22, groundY); ctx.lineTo(sx + 42, groundY); ctx.fill(); }
  }
  if (!window.cars) window.cars = [{x:400,dir:1,spd:3.2,c:'#f97316',w:42},{x:1600,dir:1,spd:3.8,c:'#38bdf8',w:38},{x:2800,dir:-1,spd:3.0,c:'#eab308',w:55},{x:3800,dir:1,spd:3.5,c:'#4ade80',w:48}];
  if (!isNight) window.cars.forEach(v => {
    v.x += v.dir * v.spd * timeSpeed; if (v.x > borderX - 80) v.dir = -1; if (v.x < 150) v.dir = 1;
    const sx = v.x - cameraX; if (sx < -60 || sx > canvas.width + 60) return;
    ctx.fillStyle = v.c; ctx.fillRect(sx - v.w/2, groundY + 14, v.w, 14);
    ctx.fillStyle = '#000'; ctx.beginPath(); ctx.arc(sx - v.w/3, groundY + 29, 4.5, 0, Math.PI*2); ctx.fill();
    ctx.beginPath(); ctx.arc(sx + v.w/3, groundY + 29, 4.5, 0, Math.PI*2); ctx.fill();
  });"""

code = code.replace(old_block, new_block)
with open("index.html", "w") as f:
    f.write(code)
print("Patch Applied Successfully!")
