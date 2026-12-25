with open("index.html", "r") as f:
    s = f.read()

avatar_js = """
// PLAYER AVATAR SYSTEM (Live Aging, Car Crash Damage, Combat & Succession)
let avatarMode = false;
let playerAv = { name: 'Vikram', x: 2200, y: 0, vy: 0, hp: 100, maxHp: 100, age: 25, ageTicks: 0, dir: 1, dead: false };
let avInput = { left: false, right: false };
let avBullets = [];

function toggleAvatarMode() {
  avatarMode = !avatarMode;
  document.getElementById('avatarToggleBtn').innerText = avatarMode ? '🕹️ Avatar: ON' : '🕹️ Avatar: OFF';
  document.getElementById('avatarPad').style.display = avatarMode ? 'flex' : 'none';
  document.getElementById('avatarHudBar').style.display = avatarMode ? 'flex' : 'none';
  if (avatarMode) {
    playerAv.x = cameraX + canvas.width / 2;
    showNews(`🕹️ Controlling ${playerAv.name} (Age ${Math.floor(playerAv.age)})! Watch out for speeding cars & gunfire!`);
  }
}

function jumpAvatar() {
  if (playerAv.y === 0) playerAv.vy = -8.5;
}

function shootAvatarGun() {
  if (!avatarMode || playerAv.dead) return;
  playBoom(340, 0.09);
  avBullets.push({ x: playerAv.x + playerAv.dir * 16, y: playerAv.y, vx: playerAv.dir * 13 });
}

function killAvatar(reason) {
  if (playerAv.dead) return;
  playerAv.dead = true;
  playerAv.hp = 0;
  document.getElementById('deathReason').innerText = `${playerAv.name} (Age ${Math.floor(playerAv.age)}) died due to: ${reason}. Choose a new successor to lead ${document.getElementById('nationName').innerText}!`;
  document.getElementById('deathModal').style.display = 'block';
  pushWorldNews(`⚰️ NATIONAL MOURNING: Leader ${playerAv.name} passed away (${reason})!`);
}

function spawnNewAvatar() {
  const n = document.getElementById('newAvName').value.trim() || 'Aryan';
  playerAv = { name: n, x: 2200, y: 0, vy: 0, hp: 100, maxHp: 100, age: 22, ageTicks: 0, dir: 1, dead: false };
  document.getElementById('deathModal').style.display = 'none';
  showNews(`👑 Long Live ${n}! New Leader (Age 22) sworn in!`);
}
"""
s = s.replace("function toggleMusic()", avatar_js + "\nfunction toggleMusic()")

# Hook Avatar Aging, Movement, Car Hitboxes, Enemy Bullets & Rendering into Main Loop
old_hud_end = "  const ampm = hour >= 12 ? 'PM' : 'AM', h12 = hour % 12 || 12;"
avatar_loop_code = """  // Avatar Timeline Aging (Ages 1 year every ~25 in-game days)
  if (!playerAv.dead) {
    playerAv.ageTicks += 0.15 * timeSpeed;
    if (playerAv.ageTicks >= 1440 * 12) {
      playerAv.ageTicks = 0;
      playerAv.age++;
      if (playerAv.age >= 85 && Math.random() < 0.35) killAvatar('Old Age (Natural Causes)');
    }
  }

  if (avatarMode && !playerAv.dead) {
    if (avInput.left)  { playerAv.x = Math.max(80, playerAv.x - 3.6); playerAv.dir = -1; }
    if (avInput.right) { playerAv.x = Math.min(WORLD_WIDTH - 80, playerAv.x + 3.6); playerAv.dir = 1; }
    // Gravity & Jump
    playerAv.y += playerAv.vy;
    if (playerAv.y < 0) playerAv.vy += 0.45;
    else { playerAv.y = 0; playerAv.vy = 0; }
    // Camera smoothly follows your Avatar!
    cameraX = Math.max(0, Math.min(WORLD_WIDTH - canvas.width, playerAv.x - canvas.width / 2));

    // Car Hitbox Danger! If hit by a fast car on the road while not jumping -> take heavy damage!
    if (!isNight && playerAv.y > -12) {
      cars.forEach(v => {
        if (Math.abs(v.x - playerAv.x) < (v.w / 2 + 8)) {
          playerAv.hp -= 1.8;
          playerAv.x += v.dir * 12;
          if (playerAv.hp <= 0) killAvatar('Hit by a Speeding Vehicle on Highway');
        }
      });
    }

    // Enemy Gunfire Danger (Terrorists & Criminals shoot back at your Avatar!)
    terrorists.forEach(tr => {
      if (Math.abs(tr.x - playerAv.x) < 120) {
        playerAv.hp -= 0.45 * timeSpeed;
        if (playerAv.hp <= 0) killAvatar('Shot by Border Terrorists');
      }
    });
    criminals.forEach(cr => {
      if (Math.abs(cr.x - playerAv.x) < 110) {
        playerAv.hp -= 0.35 * timeSpeed;
        if (playerAv.hp <= 0) killAvatar('Killed in Bank Robbery Shootout');
      }
    });

    // Avatar Bullets hitting Terrorists, Criminals or Rebels
    for (let b = avBullets.length - 1; b >= 0; b--) {
      const ab = avBullets[b]; ab.x += ab.vx;
      const sx = ab.x - cameraX;
      ctx.fillStyle = '#fde047'; ctx.fillRect(sx, groundY - 16 + ab.y, 12, 3.5);
      const hitT = terrorists.find(tr => Math.abs(tr.x - ab.x) < 22);
      const hitC = criminals.find(cr => Math.abs(cr.x - ab.x) < 22);
      if (hitT) {
        hitT.hp -= 45; avBullets.splice(b, 1);
        if (hitT.hp <= 0) { terrorists.splice(terrorists.indexOf(hitT), 1); treasury += 250; showNews('🎯 You eliminated a Terrorist! +$250'); }
        continue;
      }
      if (hitC) {
        hitC.hp -= 45; avBullets.splice(b, 1);
        if (hitC.hp <= 0) { criminals.splice(criminals.indexOf(hitC), 1); treasury += 200; showNews('🔫 You neutralized a Bank Robber! +$200'); }
        continue;
      }
      if (Math.abs(ab.x - playerAv.x) > 500) avBullets.splice(b, 1);
    }

    // Draw Your Avatar (Gold Crown / Suit; Hair turns Silver after Age 60!)
    const avY = groundY + playerAv.y;
    drawStickman(playerAv.x, avY, playerAv.age >= 60 ? '#e2e8f0' : '#facc15', (avInput.left || avInput.right) ? Date.now()*0.018 : 0, true, 'army');
    const asx = playerAv.x - cameraX;
    ctx.fillStyle = '#facc15'; ctx.font = 'bold 10px sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(`👑 ${playerAv.name} (${Math.floor(playerAv.age)}y)`, asx, avY - 38);

    document.getElementById('avNameAge').innerText = `👑 ${playerAv.name} (Age: ${Math.floor(playerAv.age)})`;
    document.getElementById('avHpText').innerText = `❤️ HP: ${Math.max(0, Math.ceil(playerAv.hp))}/100`;
  }
  const ampm = hour >= 12 ? 'PM' : 'AM', h12 = hour % 12 || 12;"""

s = s.replace(old_hud_end, avatar_loop_code)

with open("index.html", "w") as f:
    f.write(s)
print("Avatar Part 2 Applied! Starting Server on 8116...")
