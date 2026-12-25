with open("index.html", "r") as f:
    s = f.read()

# 1. Center camera right on the Border + Terrorist clash zone when clicking FIRE!
s = s.replace("jumpTo(borderX - 60);", "jumpTo(borderX + 40);")

# 2. Draw visible Red Alert Tag & HP Bar above every Terrorist + Auto-focus when they spawn!
old_draw = "drawStickman(tr.x, groundY, '#ef4444', Date.now()*0.012, true);"
new_draw = """drawStickman(tr.x, groundY, '#ef4444', Date.now()*0.012, true);
    const tsx = tr.x - cameraX;
    if (tsx > -30 && tsx < canvas.width + 30) {
      ctx.fillStyle = '#ef4444'; ctx.font = 'bold 10px sans-serif'; ctx.textAlign = 'center';
      ctx.fillText('⚠️ TERRORIST', tsx, groundY - 38);
      ctx.fillStyle = '#000'; ctx.fillRect(tsx - 12, groundY - 34, 24, 3);
      ctx.fillStyle = '#ef4444'; ctx.fillRect(tsx - 12, groundY - 34, 24 * Math.max(0, tr.hp/100), 3);
    }"""
s = s.replace(old_draw, new_draw)

# 3. Ensure terrorists spawn closer to border (borderX + 120) so they are immediately visible!
s = s.replace("terrorists.push({ x: borderX + 80 + t*30, hp: 100 });",
              "terrorists.push({ x: borderX + 110 + t*25, hp: 100 });")

with open("index.html", "w") as f:
    f.write(s)
print("Terrorist Visibility & Camera Focus Fixed! Starting Server on 8088...")
