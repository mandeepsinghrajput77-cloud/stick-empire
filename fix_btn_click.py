with open("index.html", "r") as f:
    s = f.read()

old_go = "async function goLandscape() {"
new_go = """async function goLandscape() {
  const rh = document.getElementById('rotateHint');
  if (rh) rh.style.setProperty('display', 'none', 'important');"""

s = s.replace(old_go, new_go)

with open("index.html", "w") as f:
    f.write(s)
print("Button Click Fixed! Starting Server on 8105...")
