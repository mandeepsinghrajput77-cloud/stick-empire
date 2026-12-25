with open("index.html", "r") as f:
    s = f.read()

# Ensure #rotateHint CSS rule is cleanly placed right before </style>
s = s.replace("@media (orientation: portrait) { #rotateHint { display: flex; } }", "")
s = s.replace("</style>", "  @media (orientation: portrait) { #rotateHint { display: flex !important; } }\n</style>")

with open("index.html", "w") as f:
    f.write(s)
print("Exact 'Phone ko Landscape Karo' Screen Restored! Starting Server on 8104...")
