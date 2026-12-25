with open("index.html", "r") as f:
    s = f.read()

future_js = """
// 1. 15-SECOND VIRAL CLIP RECORDER (YouTube Shorts / Reels Ready)
let isRecording = false;
function recordViralClip() {
  if (isRecording) return;
  const targetCanvas = document.getElementById('warScreen').style.display === 'block'
    ? document.getElementById('warCanvas')
    : (document.getElementById('summitScreen').style.display === 'block' ? document.getElementById('summitCanvas') : canvas);
  try {
    const stream = targetCanvas.captureStream(30);
    const recorder = new MediaRecorder(stream, { mimeType: 'video/webm' });
    const chunks = [];
    recorder.ondataavailable = e => { if (e.data.size > 0) chunks.push(e.data); };
    recorder.onstop = () => {
      const blob = new Blob(chunks, { type: 'video/webm' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url; a.download = 'StickEmpire_Short_Clip.webm'; a.click();
      isRecording = false;
      document.getElementById('recBtn').innerText = '🔴 REC 15s';
      showNews('🎬 15s Viral Clip Saved to Downloads! Ready for Shorts/Reels!');
    };
    recorder.start();
    isRecording = true;
    let sec = 15;
    showNews('🔴 Recording 15s Battle/Summit Highlight...');
    const timer = setInterval(() => {
      sec--;
      document.getElementById('recBtn').innerText = `⏹️ ${sec}s`;
      if (sec <= 0) { clearInterval(timer); recorder.stop(); }
    }, 1000);
  } catch (e) {
    alert("Screen recording browser mein supported nahi hai, phone ka screen recorder use karein!");
  }
}

// 2. CYBER WARFARE (HACK ENEMY BANK) & SPACE SATELLITE
let satellites = 0;
function launchSatellite() {
  if (treasury < 2500) { alert("Space Satellite ke liye $2500 chahiye!"); return; }
  treasury -= 2500; satellites++;
  showNews(`🛰️ Spy Satellite #${satellites} in Orbit! Global Intel & Tech Income Boosted!`);
  saveGame();
}

function cyberHack(id) {
  const c = countries.find(x => x.id === id);
  if (!c) return;
  if (treasury < 500) { alert("Cyber Attack ke liye $500 chahiye!"); return; }
  treasury -= 500;
  if (Math.random() < 0.68) {
    const stolen = Math.floor(c.gdp * 0.25);
    treasury += stolen;
    c.army = Math.max(10, Math.floor(c.army * 0.9));
    showNews(`💻 CYBER HACK SUCCESS! Drained $${stolen} from ${c.name}'s Central Bank!`);
  } else {
    showNews(`⚠️ Cyber Firewall Blocked! ${c.name} traced your hack!`, true);
  }
  renderWorldList();
}

// 3. CUSTOM SCENARIO & MOD EDITOR (190 NATIONS)
function openModEditor() {
  const sel = document.getElementById('modCountrySelect');
  sel.innerHTML = countries.map(c => `<option value="${c.id}">#${c.id} ${c.flag || '🏳️'} ${c.name}</option>`).join('');
  loadModCountry();
  toggleModal('modModal');
}
function loadModCountry() {
  const c = countries.find(x => x.id == document.getElementById('modCountrySelect').value);
  if (!c) return;
  document.getElementById('modFlag').value = c.flag || '🏳️';
  document.getElementById('modName').value = c.name;
  document.getElementById('modArmy').value = c.army;
}
function saveModCountry() {
  const c = countries.find(x => x.id == document.getElementById('modCountrySelect').value);
  if (!c) return;
  c.flag = document.getElementById('modFlag').value || '🏳️';
  c.name = document.getElementById('modName').value || c.name;
  c.army = Math.max(10, parseInt(document.getElementById('modArmy').value) || c.army);
  openModEditor();
  showNews(`🛠️ Mod Updated: ${c.flag} ${c.name} (Army: ${c.army})`);
}
function loadWW3Preset() {
  countries.slice(0, 15).forEach((c, i) => {
    c.army = 4000 + i * 200; c.tanks = 80; c.jets = 60; c.missiles = 30;
  });
  treasury += 15000;
  toggleModal('modModal');
  showNews('🔥 2030 WW3 SCENARIO LOADED! All Top 15 Nations Armed to the Teeth!', true);
}
function exportModCode() {
  const modData = btoa(unescape(encodeURIComponent(JSON.stringify(countries.slice(0, 30).map(c => ({ id: c.id, name: c.name, flag: c.flag || '🏳️', army: c.army }))))));
  prompt("Copy this Scenario Code & share with friends:", modData);
}
function importModCode() {
  const code = prompt("Paste Friend's Scenario Code:");
  if (!code) return;
  try {
    const arr = JSON.parse(decodeURIComponent(escape(atob(code))));
    arr.forEach(m => { const c = countries.find(x => x.id === m.id); if (c) { c.name = m.name; c.flag = m.flag; c.army = m.army; } });
    toggleModal('modModal');
    showNews('📥 Custom Scenario Mod Loaded Successfully!');
  } catch(e) { alert("Invalid Scenario Code!"); }
}
"""

s = s.replace("function renameNation()", future_js + "\nfunction renameNation()")
s = s.replace("<b>#${c.id} ${c.name}</b>", "<b>#${c.id} ${c.flag || '🏳️'} ${c.name}</b>")

with open("index.html", "w") as f:
    f.write(s)
print("Future Part 2 Applied!")
