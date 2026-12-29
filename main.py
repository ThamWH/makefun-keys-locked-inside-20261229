import os
sentence = "We didn't lock you out, we staged an intervention: jingle us at 2am again and the doormat gets custody of you tonight.\n"
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(sentence)
