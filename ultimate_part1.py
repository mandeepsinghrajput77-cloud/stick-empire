with open("index.html", "r") as f:
    s = f.read()

# 1. Add World Cup / Olympics Button & Nuclear Status in Top HUD
s = s.replace('<button onclick="openModEditor()" style="border-color:#c084fc; padding:3px 7px;">🛠️ Mod</button>',
              '<button onclick="openWorldCup()" style="border-color:#facc15; color:#facc15; padding:3px 7px;">🏆 World Cup</button><button onclick="openModEditor()" style="border-color:#c084fc; padding:3px 7px;">🛠️ Mod</button>')

# 2. Add Nuclear Silo & Intelligence HQ in Build & Army Modal
s = s.replace('<button onclick="launchSatellite()">🛰️ Space Sat ($2500)</button>',
              '<button onclick="launchSatellite()">🛰️ Space Sat ($2500)</button><button onclick="buildNuke()">☢️ Nuclear Silo ($4000)</button><button onclick="recruitSpy()">🕵️ Spy Agent ($800)</button>')

# 3. Add Ally & Spy Buttons to every country in 190 Countries Modal
s = s.replace('<button onclick="cyberHack(${c.id})" style="border-color:#c084fc;">💻 Hack</button>',
              '<button onclick="formAlliance(${c.id})" style="border-color:#38bdf8;">🛡️ Ally</button><button onclick="sendSpyMission(${c.id})" style="border-color:#facc15;">🕵️ Spy</button><button onclick="cyberHack(${c.id})" style="border-color:#c084fc;">💻 Hack</button>')

# 4. Add Nuclear Strike Button in War Screen
s = s.replace('<button onclick="fireHypersonic()" style="border-color:#f97316;">⚡ Hypersonic ($1100)</button>',
              '<button onclick="fireHypersonic()" style="border-color:#f97316;">⚡ Hypersonic ($1100)</button><button onclick="fireNukeWar()" style="background:#7e22ce; border-color:#facc15;">☢️ NUKE!</button>')

with open("index.html", "w") as f:
    f.write(s)
print("Ultimate Part 1 Applied!")
