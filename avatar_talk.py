with open("index.html", "r") as f:
    s = f.read()

# 1. Add '💬 Talk' button right next to '🔫 SHOOT' in Avatar Controls
s = s.replace('<button onpointerdown="shootAvatarGun()" style="padding:12px 20px; font-size:14px; background:#dc2626; border:2px solid #fde047;">🔫 SHOOT</button>',
              '<div style="display:flex; gap:8px;"><button onpointerdown="talkToNearby()" style="padding:12px 15px; font-size:13px; background:#0284c7; border:2px solid #38bdf8;">💬 Talk</button><button onpointerdown="shootAvatarGun()" style="padding:12px 18px; font-size:14px; background:#dc2626; border:2px solid #fde047;">🔫 SHOOT</button></div>')

# 2. Add Talk Logic & Speech Bubble Rendering above Avatar and Citizen
talk_js = """
let activeChat = null;
function talkToNearby() {
  if (!avatarMode || playerAv.dead) return;
  let speaker = 'Citizen', reply = 'Namaste Leader! Our city is growing fast!';
  const nearbyCit = citizens.find(c => Math.abs(c.x - playerAv.x) < 65);
  if (Math.abs(playerAv.x - borderX) < 120) {
    speaker = 'Border Soldier';
    reply = 'Jai Hind Sir! All border posts are on high alert!';
  } else if (Math.abs(playerAv.x - policeCar.x) < 100) {
    speaker = 'Police Officer';
    reply = 'Patrolling the streets Sir! Law and order is under control.';
  } else if (nearbyCit) {
    const lines = [
      'Thank you for building parks and hospitals for us!',
      'Factory production is booming, economy feels strong!',
      'We feel safe with our Police and Army guarding us!',
      'Hope we win the next World Cup trophy!'
    ];
    reply = lines[Math.floor(Math.random() * lines.length)];
  } else {
    reply = 'Hello citizens! Keep working hard to build our nation!';
  }
  activeChat = { x: playerAv.x, you: `Hello ${speaker}! How is everything?`, them: reply, timer: 240 };
  approvalRating = Math.min(100, approvalRating + 2);
}
"""
s = s.replace("function shootAvatarGun()", talk_js + "\nfunction shootAvatarGun()")

# Render Speech Bubbles in Main Loop when talking
old_av_label = "ctx.fillText(`👑 ${playerAv.name} (${Math.floor(playerAv.age)}y)`, asx, avY - 38);"
new_av_label = """ctx.fillText(`👑 ${playerAv.name} (${Math.floor(playerAv.age)}y)`, asx, avY - 38);
    if (activeChat && activeChat.timer > 0) {
      activeChat.timer--;
      drawSpeechBubble(ctx, asx - 45, avY - 52, activeChat.you, '#38bdf8');
      drawSpeechBubble(ctx, asx + 75, avY - 94, activeChat.them, '#4ade80');
    }"""
s = s.replace(old_av_label, new_av_label)

with open("index.html", "w") as f:
    f.write(s)
print("Avatar Citizen Chat Added! Starting Server on 8117...")
