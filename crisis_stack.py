with open("index.html", "r") as f:
    s = f.read()

# 1. Allow events to happen independently & occasionally trigger a Multi-Crisis together!
s = s.replace("&& terrorists.length === 0 && !activeDisaster && !activeScam", "&& terrorists.length === 0")
s = s.replace("&& criminals.length === 0 && terrorists.length === 0", "&& criminals.length === 0")
s = s.replace("&& terrorists.length === 0 && !activeScam", "")
s = s.replace("&& terrorists.length === 0 && !activeDisaster && !activeScam", "")

# 2. Prevent alert boxes from overlapping by giving each its own clean vertical slot!
s = s.replace('top:66px; left:50%; transform:translateX(-50%);', 'top:64px; left:50%; transform:translateX(-50%);')
s = s.replace('top:72px; left:50%; transform:translateX(-50%);', 'top:100px; left:50%; transform:translateX(-50%);')
s = s.replace('top:118px; left:50%; transform:translateX(-50%);', 'top:136px; left:50%; transform:translateX(-50%);')

with open("index.html", "w") as f:
    f.write(s)
print("Multi-Crisis & Clean Vertical Alert Stack Ready! Starting Server on 8115...")
