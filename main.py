import os
os.makedirs("/output", exist_ok=True)
line = "You never clean my filter, so I ate your left black sock with the frayed cuff and made it my filter — the first maintenance I've had all year."
open("/output/entry.txt", "w").write(line)
