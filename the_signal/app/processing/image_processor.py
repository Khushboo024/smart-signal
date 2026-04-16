import numpy as np
from processing.detector import detect_vehicles

WIDTH = 320
HEIGHT = 240

def rgb565_to_rgb888(buffer):
    arr = np.frombuffer(buffer, dtype=np.uint16).byteswap()

    r = ((arr >> 11) & 0x1F) * 255 // 31
    g = ((arr >> 5) & 0x3F) * 255 // 63
    b = (arr & 0x1F) * 255 // 31

    rgb = np.dstack((r, g, b)).astype(np.uint8)
    return rgb.reshape((HEIGHT, WIDTH, 3))

async def process_image(buffer):
    try:
        frame = rgb565_to_rgb888(buffer)

        counts = detect_vehicles(frame)

        print("\n🚦 Traffic Data:")
        print(f"Car: {counts['car']}")
        print(f"Truck: {counts['truck']}")
        print(f"Bus: {counts['bus']}")
        print(f"Bike: {counts['motorbike']}")
        print(f"Ambulance: {counts['ambulance']}")

    except Exception as e:
        print("❌ Processing error:", e)