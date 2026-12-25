with open("index.html", "r") as f:
    s = f.read()

# 1. Add Custom In-Game Modal for Guard Allocation & Renaming (Replaces browser prompt!)
custom_prompt_html = """
<div id="customInputModal" class="modal" style="z-index:92; border-color:#38bdf8; max-width:360px;">
  <div style="display:flex; justify-content:space-between; border-bottom:1px solid #334155; padding-bottom:5px;">
    <b id="ciTitle" style="color:#38bdf8;">Input</b>
    <span onclick="toggleModal('customInputModal')" style="color:#ef4444; font-weight:bold;">✖</span>
  </div>
  <p id="ciDesc" style="margin:8px 0; color:#cbd5e1; font-size:11px;"></p>
  <input type="text" id="ciTextVal" style="width:100%; padding:7px; margin-bottom:8px;">
  <input type="range" id="ciSlider" min="0" max="100" style="width:100%; margin-bottom:8px; display:none;" oninput="document.getElementById('ciTextVal').value = this.value">
  <div style="display:flex; justify-content:flex-end; gap:8px;">
    <button onclick="toggleModal('customInputModal')" style="border-color:#ef4444;">Cancel</button>
    <button id="ciConfirmBtn" style="background:#15803d; border-color:#4ade80; padding:6px 14px;">✅ Confirm</button>
  </div>
</div>
"""
s = s.replace('<div id="worldModal" class="modal">', custom_prompt_html + '\n<div id="worldModal" class="modal">')

# 2. Replace browser prompt() in setBorderGuards(), renameNation(), and renameAnnexed()
new_ui_helpers = """
function openCustomInput(title, desc, defaultVal, isNumber, maxNum, onSave) {
  document.getElementById('ciTitle').innerText = title;
  document.getElementById('ciDesc').innerText = desc;
  const inp = document.getElementById('ciTextVal');
  const sld = document.getElementById('ciSlider');
  inp.type = isNumber ? 'number' : 'text';
  inp.value = defaultVal;
  if (isNumber) {
    sld.style.display = 'block'; sld.max = maxNum; sld.value = defaultVal;
  } else {
    sld.style.display = 'none';
  }
  document.getElementById('ciConfirmBtn').onclick = () => {
    onSave(inp.value);
    toggleModal('customInputModal');
  };
  toggleModal('customInputModal');
}

function setBorderGuards() {
  openCustomInput(
    '🛡️ Border Guard Deployment',
    `Total Army: ${myTotalArmy} soldiers. Slider ya number se border guards chuno (0 se ${myTotalArmy}):`,
    borderGuards, true, myTotalArmy,
    (val) => {
      if (val !== '' && !isNaN(val)) {
        borderGuards = Math.max(0, Math.min(myTotalArmy, parseInt(val)));
        showNews(`🛡️ Border Guard Force: ${borderGuards} Soldiers on Border!`);
        saveGame();
      }
    }
  );
}
"""

# Replace old setBorderGuards & renameNation
old_guard_fn = s[s.find("function setBorderGuards()"):s.find("function shootTerrorists()")]
s = s.replace(old_guard_fn, new_ui_helpers + "\n")

old_rename_fn = """function renameNation() {
  const n = prompt("Apne Desh ka naam likho:", document.getElementById('nationName').innerText);
  if (n && n.trim()) {
    document.getElementById('nationName').innerText = n.trim();
    document.getElementById('territorySwitch').options[0].text = "🏠 Home: " + n.trim();
  }
}"""
new_rename_fn = """function renameNation() {
  openCustomInput('🏳️ Rename Your Nation', 'Apne Desh ka naya naam likho:', document.getElementById('nationName').innerText, false, 0, (n) => {
    if (n && n.trim()) {
      document.getElementById('nationName').innerText = n.trim();
      document.getElementById('territorySwitch').options[0].text = "🏠 Home: " + n.trim();
      saveGame();
    }
  });
}"""
s = s.replace(old_rename_fn, new_rename_fn)

# 3. Auto re-lock landscape whenever keyboard closes
s = s.replace("window.addEventListener('resize', resize);",
              "window.addEventListener('resize', () => { resize(); if (screen.orientation && screen.orientation.lock) screen.orientation.lock('landscape').catch(()=>{}); });")

with open("index.html", "w") as f:
    f.write(s)
print("No More Portrait Popups! Starting Server on 8100...")
