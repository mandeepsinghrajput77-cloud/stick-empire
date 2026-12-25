with open("index.html", "r") as f:
    s = f.read()

# Move #newsTicker to the very bottom-left above controls so it NEVER overlaps #threatBar!
s = s.replace('position: fixed; top: 38px; left: 50%; transform: translateX(-50%);',
              'position: fixed; bottom: 48px; left: 10px; transform: none; max-width: 60%;')

# Make #threatBar sleek and compact right below the top HUD
s = s.replace('top:38px; left:50%; transform:translateX(-50%); background:rgba(153,27,27,0.96); border:1px solid #fde047; padding:5px 10px;',
              'top:66px; left:50%; transform:translateX(-50%); background:rgba(15,23,42,0.95); border:1px solid #ef4444; padding:4px 10px;')

with open("index.html", "w") as f:
    f.write(s)
print("UI Overlap Fixed! Starting Server on 8106...")
