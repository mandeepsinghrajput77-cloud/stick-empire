with open("index.html", "r") as f:
    s = f.read()

# 1. Tag all default buildings with territory: 'home' & give each annexed country its own buildings!
s = s.replace("{ name: 'Village Huts',", "{ territory: 'home', name: 'Village Huts',")
s = s.replace("{ name: 'Wheat Farm [Wheat]',", "{ territory: 'home', name: 'Wheat Farm [Wheat]',")
s = s.replace("{ name: 'City Apartments',", "{ territory: 'home', name: 'City Apartments',")
s = s.replace("{ name: 'Public School',", "{ territory: 'home', name: 'Public School',")
s = s.replace("{ name: 'Central Bank',", "{ territory: 'home', name: 'Central Bank',")
s = s.replace("{ name: 'City Hospital',", "{ territory: 'home', name: 'City Hospital',")
s = s.replace("{ name: 'Police Station',", "{ territory: 'home', name: 'Police Station',")
s = s.replace("{ name: 'Central Park',", "{ territory: 'home', name: 'Central Park',")
s = s.replace("{ name: 'Steel Factory [Steel]',", "{ territory: 'home', name: 'Steel Factory [Steel]',")
s = s.replace("{ name: 'National Border',", "{ territory: 'home', name: 'National Border',")

# Give newly conquered country its own starter buildings (Town Hall, Jail, Border)
old_conquer = "const sel = document.getElementById('territorySwitch'), opt = document.createElement('option');"
new_conquer = """buildings.push(
    { territory: c.name, name: c.name + ' Town Hall', x: 1600, w: 140, h: 80, color: '#7e22ce', type: 'work' },
    { territory: c.name, name: c.name + ' State Jail', x: 2200, w: 130, h: 75, color: '#334155', type: 'jail' },
    { territory: c.name, name: c.name + ' Border', x: borderX, w: 50, h: 110, color: '#dc2626', type: 'border' }
  );
  const sel = document.getElementById('territorySwitch'), opt = document.createElement('option');"""
s = s.replace(old_conquer, new_conquer)

# Construct buildings ONLY in activeTerritory!
s = s.replace("buildings.push({ name: label,", "buildings.push({ territory: activeTerritory, name: label,")
s = s.replace("buildings.push({ name: name,", "buildings.push({ territory: activeTerritory, name: name,")

# Render ONLY buildings belonging to activeTerritory!
s = s.replace("buildings.forEach(b => {",
              "buildings.filter(b => (b.territory || 'home') === activeTerritory).forEach(b => {")
s = s.replace("ctx.fillText(activeTerritory === 'home' ? b.name : activeTerritory + ' ' + b.name.split(' ')[0], sx, groundY - b.h - 6);",
              "ctx.fillText(b.name, sx, groundY - b.h - 6);")

# 2. Add Rebellion in Annexed Countries + Jail Arrest + Election & School Happiness!
s = s.replace("let terrorists = [], criminals = [];",
              "let terrorists = [], criminals = [], rebels = [], jailedCount = 0, approvalRating = 78, electionTimer = 0;")

rebel_code = """  // Annexed Country Rebel Leaders Uprising + Police Arrest to Jail
  if (Math.random() < 0.0012 * timeSpeed && rebels.length === 0) {
    const annexedList = countries.filter(c => c.conquered);
    if (annexedList.length > 0) {
      const rCountry = annexedList[Math.floor(Math.random() * annexedList.length)];
      rebels.push({ territory: rCountry.name, x: 1750, hp: 100 });
      showNews(`🔥 REBELLION: Rebel Leader protesting in ${rCountry.name}! Send Police to Jail him!`, true);
    }
  }
  for (let r = rebels.length - 1; r >= 0; r--) {
    const rb = rebels[r];
    if (rb.territory === activeTerritory) {
      drawStickman(rb.x, groundY, '#f97316', Date.now()*0.015, true);
      const rsx = rb.x - cameraX;
      ctx.fillStyle = '#f97316'; ctx.font = 'bold 10px sans-serif'; ctx.textAlign = 'center';
      ctx.fillText('✊ REBEL LEADER', rsx, groundY - 36);
      if (policeCount > 0 && Math.abs(rb.x - policeCar.x) < 85) {
        rb.hp -= 1.5 * timeSpeed;
        if (rb.hp <= 0) {
          rebels.splice(r, 1); jailedCount++;
          showNews(`⛓️ Rebel Leader arrested & locked in ${activeTerritory} Jail! (Jailed: ${jailedCount})`);
        }
      }
    }
  }
  // Periodic National Election & School Growth
  electionTimer += timeSpeed;
  if (electionTimer > 3600) {
    electionTimer = 0;
    const wonElection = approvalRating >= 50;
    approvalRating = wonElection ? Math.min(98, approvalRating + 5) : 60;
    showNews(wonElection ? `🗳️ ELECTION WON! Citizens re-elected you (${approvalRating}% Approval)! +$1000` : `🗳️ Close Election! Approval reset to 60%`);
    if (wonElection) treasury += 1000;
  }
  const ampm = hour >= 12 ? 'PM' : 'AM', h12 = hour % 12 || 12;"""

s = s.replace("  const ampm = hour >= 12 ? 'PM' : 'AM', h12 = hour % 12 || 12;", rebel_code)

# Allow 'Send Police' button to also arrest Rebel Leaders in Annexed Territories!
old_disp = "const target = terrorists.length > 0 ? terrorists[0] : criminals[0];"
new_disp = "const target = terrorists.length > 0 ? terrorists[0] : (rebels.find(r => r.territory === activeTerritory) || criminals[0]);"
s = s.replace(old_disp, new_disp)

with open("index.html", "w") as f:
    f.write(s)
print("Empire V4 Applied! Starting Server on 8090...")
