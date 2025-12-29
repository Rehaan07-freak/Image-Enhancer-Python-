import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

# ---------- Step 1: Load the image ----------
img_path = input("Enter image filename (e.g., sample.jpg): ")
try:
    img = Image.open(img_path)
except FileNotFoundError:
    print("Error: Image not found. Make sure the file is in the same folder.")
    exit()

img_array = np.array(img)

# ---------- Step 2: Calculate average brightness ----------
brightness = np.mean(img_array)
print("\nAverage Brightness Value:", round(brightness, 2))

# ---------- Step 3: Classify the image ----------
if brightness < 80:
    classification = "Dark"
elif brightness > 180:
    classification = "Bright"
else:
    classification = "Normal"

print("Image Classification:", classification)

# ---------- Step 4: Enhance dark images ----------
if classification == "Dark":
    factor = 5.0 if brightness < 65 else 3.0  # Brightness scaling factor
    enhanced = np.clip(img_array * factor, 0, 255).astype(np.uint8)
    print("Enhancement Applied: Brightness increased by factor", factor)
else:
    enhanced = img_array
    print("No enhancement needed.")

# ---------- Step 5: Display original and enhanced images ----------
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.title("Original Image")
plt.imshow(img_array)
plt.axis("off")

plt.subplot(1, 2, 2)
plt.title("Enhanced Image")
plt.imshow(enhanced)
plt.axis("off")

plt.tight_layout()
plt.show()
