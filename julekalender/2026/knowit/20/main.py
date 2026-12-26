import numpy as np
from PIL import Image

img = Image.open("portrett.png").convert("RGB")
bits = np.asarray(img).reshape(-1, 8) & 1
bytes = np.packbits(bits).tobytes()

message_bytes = bytes.split(b"\x00", 1)[0]
message = message_bytes.decode()
print(message.split()[-1].replace(".", ""), sum(message_bytes))
print(message)
