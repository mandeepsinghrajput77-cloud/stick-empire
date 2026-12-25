with open("index.html", "r") as f:
    s = f.read()

# Set event frequency to roughly 1 event every 6-8 seconds, strictly one active alert at a time!
s = s.replace("Math.random() < 0.00018 * timeSpeed && terrorists.length === 0 && !activeDisaster && !activeScam",
              "Math.random() < 0.0008 * timeSpeed && terrorists.length === 0 && !activeDisaster && !activeScam")

s = s.replace("Math.random() < 0.00022 * timeSpeed && criminals.length === 0 && terrorists.length === 0",
              "Math.random() < 0.0009 * timeSpeed && criminals.length === 0 && terrorists.length === 0")

s = s.replace("Math.random() < 0.00008 * timeSpeed && terrorists.length === 0",
              "Math.random() < 0.0006 * timeSpeed && terrorists.length === 0 && !activeScam")

s = s.replace("Math.random() < 0.00006 * timeSpeed && terrorists.length === 0 && !activeDisaster",
              "Math.random() < 0.0005 * timeSpeed && terrorists.length === 0 && !activeDisaster && !activeScam")

s = s.replace("setInterval(generateGlobalNews, 28000);",
              "setInterval(generateGlobalNews, 8000);")

with open("index.html", "w") as f:
    f.write(s)
print("6-8 Second Balanced Pacing Set! Starting Server on 8114...")
