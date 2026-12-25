with open("index.html", "r") as f:
    s = f.read()

# 1. Remove CSS 90deg rotate wrapper & restore normal full viewport
start_css = s.find("@media screen and (orientation: portrait)")
if start_css != -1:
    end_css = s.find("</style>", start_css)
    s = s[:start_css] + "@media (orientation: portrait) { #rotateHint { display: flex; } }\n" + s[end_css:]

s = s.replace('<div id="landscapeRoot">\n', '').replace('\n</div>\n</body>', '\n</body>')

# 2. Restore normal window width/height & pointer coordinates
old_res = """function isPortraitMode() { return window.innerHeight > window.innerWidth; }
function getLogicalW() { return isPortraitMode() ? window.innerHeight : window.innerWidth; }
function getLogicalH() { return isPortraitMode() ? window.innerWidth : window.innerHeight; }
function resize() { canvas.width = getLogicalW(); canvas.height = getLogicalH(); }"""
s = s.replace(old_res, "function resize() { canvas.width = window.innerWidth; canvas.height = window.innerHeight; }")

s = s.replace("startDragX = isPortraitMode() ? e.clientY : e.clientX;", "startDragX = e.clientX;")
s = s.replace("((isPortraitMode() ? e.clientY : e.clientX) - startDragX)", "(e.clientX - startDragX)")
s = s.replace("getLogicalW()", "window.innerWidth").replace("getLogicalH()", "window.innerHeight")

with open("index.html", "w") as f:
    f.write(s)
print("Restored Fullscreen Landscape Button! Starting Server on 8103...")
