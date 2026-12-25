with open("index.html", "r") as f:
    s = f.read()

s = s.replace("workList =,", "workList = [750, 1950, 2350, 2700, 3550],")
s = s.replace("workList = ,", "workList = [750, 1950, 2350, 2700, 3550],")
s = s.replace("citizens =,", "citizens = [],")
s = s.replace("citizens = ,", "citizens = [],")
s = s.replace("name.split(' ')[0]", "name.split(' ')[0]")

with open("index.html", "w") as f:
    f.write(s)
print("Fixed! Script tags:", s.count("<script>"), "Close tags:", s.count("</script>"))
