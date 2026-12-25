with open("index.html", "r") as f:
    s = f.read()

# 1. Remove the blocking rotateHint completely
s = s.replace('@media (orientation: portrait) { #rotateHint { display: flex; } }', '')

# 2. Add Auto-Fullscreen Landscape on ANY first screen touch + PWA App Manifest tags!
pwa_tags = """<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="screen-orientation" content="landscape">"""
s = s.replace('<title>', pwa_tags + '\n<title>')

auto_lock_js = """
document.addEventListener('pointerdown', function firstTapLandscape() {
  goLandscape();
  document.removeEventListener('pointerdown', firstTapLandscape);
}, { once: true });
"""
s = s.replace("async function goLandscape()", auto_lock_js + "\nasync function goLandscape()")

with open("index.html", "w") as f:
    f.write(s)
print("Auto-Landscape on Touch & PWA App Mode Ready! Starting Server on 8101...")
