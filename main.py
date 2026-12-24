import os
line = 'Greek yogurt + cottage cheese swirl, frozen peas thawed under the tap, chili crisp, crushed peanuts, squeeze of lemon: 40g protein, zero cooking, one bowl.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
