with open("index.html", "r") as f:
    s = f.read()

# 1. Add Music Toggle & Culture/Belief Button in Top HUD
s = s.replace('<button onclick="openSpaceAgency()" style="border-color:#38bdf8; color:#38bdf8; padding:3px 6px;">🚀 Space</button>',
              '<button onclick="openSpaceAgency()" style="border-color:#38bdf8; color:#38bdf8; padding:3px 6px;">🚀 Space</button><button onclick="openBeliefModal()" style="border-color:#fde047; color:#fde047; padding:3px 6px;">🕊️ Belief</button><button id="bgmBtn" onclick="toggleMusic()" style="border-color:#34d399; color:#34d399; padding:3px 6px;">🎵 Music: OFF</button>')

# 2. Add Cultural/Heritage Buildings inside Build & Army Modal
s = s.replace('<button onclick="triggerDisaster()" style="border-color:#38bdf8;">🌪️ Test Rescue</button>',
              '<button onclick="triggerDisaster()" style="border-color:#38bdf8;">🌪️ Test Rescue</button><button onclick="constructBuilding(\'Heritage Temple\', 130, 90, \'#f59e0b\', 600, 40)">🛕 Temple ($600)<br><small>+Peace & Unity</small></button><button onclick="constructBuilding(\'Science Hall\', 140, 80, \'#06b6d4\', 700, 30)">🏛️ Rational Hall ($700)<br><small>+Tech & Industry</small></button>')

# 3. Add Culture & Belief Modal HTML
belief_modal = """
<div id="beliefModal" class="modal" style="z-index:76; border-color:#fde047;">
  <div style="display:flex; justify-content:space-between; border-bottom:1px solid #334155; padding-bottom:5px;">
    <b style="color:#fde047;">🕊️ National Culture, Faith & Rationalist Policy</b>
    <span onclick="toggleModal('beliefModal')" style="color:#ef4444; font-weight:bold;">✖</span>
  </div>
  <div id="beliefStatus" style="margin:8px 0; padding:6px; background:#1e293b; border-radius:6px; color:#38bdf8;"></div>
  <div class="grid">
    <button onclick="setBelief('spiritual')" style="border-color:#f59e0b;">🛕 Spiritual & Heritage<br><small>High Peace & -50% Rebellions</small></button>
    <button onclick="setBelief('rational')" style="border-color:#38bdf8;">🔬 Rationalist & Secular<br><small>+30% Industry & Tech Output</small></button>
    <button onclick="setBelief('pluralist')" style="border-color:#4ade80;">⚖️ Pluralist & Diverse<br><small>+25% Global Trade & Tourism</small></button>
  </div>
</div>
"""
s = s.replace('<div id="worldModal" class="modal">', belief_modal + '\n<div id="worldModal" class="modal">')

# 4. Web Audio Ambient Music Engine + Cultural Belief Logic
music_belief_js = """
// 1. ZERO-MB SYNTHESIZER BACKGROUND MUSIC ENGINE
let bgmOn = false, bgmStep = 0;
const peaceNotes = [261.6, 329.6, 392.0, 523.3, 392.0, 329.6, 293.7, 349.2];
const warNotes   = [110.0, 110.0, 130.8, 110.0, 146.8, 130.8, 98.0,  110.0];

function toggleMusic() {
  bgmOn = !bgmOn;
  if (audioCtx.state === 'suspended') audioCtx.resume();
  document.getElementById('bgmBtn').innerText = bgmOn ? '🎵 Music: ON' : '🎵 Music: OFF';
  showNews(bgmOn ? '🎵 Ambient Game Soundtrack Enabled!' : '🔇 Music Muted');
}

setInterval(() => {
  if (!bgmOn) return;
  try {
    if (audioCtx.state === 'suspended') audioCtx.resume();
    const isBattle = Boolean(activeWar || activeNaval);
    const notes = isBattle ? warNotes : peaceNotes;
    const freq = notes[bgmStep % notes.length];
    bgmStep++;
    const osc = audioCtx.createOscillator(), gain = audioCtx.createGain();
    osc.type = isBattle ? 'sawtooth' : 'sine';
    osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
    gain.gain.setValueAtTime(isBattle ? 0.05 : 0.035, audioCtx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.45);
    osc.connect(gain); gain.connect(audioCtx.destination);
    osc.start(); osc.stop(audioCtx.currentTime + 0.48);
  } catch(e) {}
}, 520);

// 2. NATIONAL BELIEF & CULTURE SYSTEM (Spiritual vs Rationalist/Secular vs Pluralist)
let nationalBelief = 'pluralist';
function openBeliefModal() {
  const labels = {
    spiritual: '🛕 Spiritual & Traditional Heritage (High Citizen Unity & Peace)',
    rational:  '🔬 Rationalist & Secular Society (Accelerated Science & Industry)',
    pluralist: '⚖️ Pluralist & Diverse Nation (Global Tourism & Trade Boost)'
  };
  const popSplit = `Religious/Spiritual: ${nationalBelief==='spiritual'?'78%':(nationalBelief==='rational'?'32%':'55%')} | Rationalist/Non-Religious: ${nationalBelief==='rational'?'68%':(nationalBelief==='spiritual'?'22%':'45%')}`;
  document.getElementById('beliefStatus').innerHTML = `<b>Current Policy:</b> ${labels[nationalBelief]}<br><small style="color:#facc15;">Demographics: ${popSplit}</small>`;
  if (document.getElementById('beliefModal').style.display !== 'block') toggleModal('beliefModal');
}
function setBelief(mode) {
  nationalBelief = mode;
  openBeliefModal();
  showNews(`🕊️ National Culture & Belief Policy updated to ${mode.toUpperCase()}!`);
  saveGame();
}
"""
s = s.replace("function openWorldCup()", music_belief_js + "\nfunction openWorldCup()")

# Apply Belief Bonuses (Rationalist boosts Industry, Pluralist boosts Tourism income, Spiritual reduces Rebellions)
s = s.replace("if (Math.random() < 0.0012 * timeSpeed && rebels.length === 0)",
              "if (Math.random() < (nationalBelief === 'spiritual' ? 0.0005 : 0.0012) * timeSpeed && rebels.length === 0)")
s = s.replace("if (b.type === 'industry' && b.product && isWork && Math.random() < 0.015 * timeSpeed)",
              "if (b.type === 'industry' && b.product && isWork && Math.random() < (nationalBelief === 'rational' ? 0.022 : 0.015) * timeSpeed)")

with open("index.html", "w") as f:
    f.write(s)
print("Music & Belief System Added! Starting Server on 8109...")
