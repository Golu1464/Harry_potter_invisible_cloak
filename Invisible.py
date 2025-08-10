import cv2
import numpy as np
import time

"""
Simple robust invisibility cloak (easy to edit)

How to edit color:
 - Change CLOAK_COLOR to one of: "red", "green", "blue", "black", "white"
 - If you need to fine-tune a color, edit the HSV_RANGES dict below.
"""

# ---------------- USER-EDITABLE SETTINGS ----------------
CLOAK_COLOR = "red"      # change to "green", "blue", "black", "white" as needed
CAM_INDEX = 0
BG_FRAMES = 60           # number of frames to capture median background
SAMPLE_WAIT = 2          # seconds to wait before capturing background
# -------------------------------------------------------

# Predefined HSV ranges (OpenCV H:0-179, S:0-255, V:0-255)
# You can adjust these values if you want finer control.
HSV_RANGES = {
    # red needs two ranges because hue wraps in HSV space
    "red":  [ (np.array([0, 120, 50]),  np.array([10, 255, 255])),
              (np.array([170,120,50]),  np.array([179,255,255])) ],
    "green":[ (np.array([35, 60,  40]), np.array([85, 255, 255])) ],
    "blue": [ (np.array([94, 60,  40]), np.array([126,255, 255])) ],
    # black = very low V regardless of hue/sat (shadows)
    "black":[ (np.array([0, 0, 0]),       np.array([179,255,50])) ],
    # white = high V + low S (desaturated bright)
    "white":[ (np.array([0, 0, 200]),     np.array([179,60,255])) ]
}

# Small helper to ensure chosen color exists
if CLOAK_COLOR not in HSV_RANGES:
    raise ValueError(f"CLOAK_COLOR '{CLOAK_COLOR}' not in HSV_RANGES. Edit the script and set one of: {list(HSV_RANGES.keys())}")

# ---------------- utility functions ----------------
def apply_clahe_v(bgr):
    """Apply CLAHE to V channel (improves robustness to lighting)."""
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    v2 = clahe.apply(v)
    hsv2 = cv2.merge([h, s, v2])
    return hsv2

def build_mask_from_ranges(hsv_frame, ranges):
    """Combine one or more HSV ranges into a single binary mask."""
    mask = None
    for (low, high) in ranges:
        m = cv2.inRange(hsv_frame, low, high)
        if mask is None:
            mask = m
        else:
            mask = cv2.bitwise_or(mask, m)
    return mask

# ---------------- main ----------------
cap = cv2.VideoCapture(CAM_INDEX)
if not cap.isOpened():
    print("ERROR: Could not open camera.")
    exit(1)

print("\nStarting... Please move out of camera view.")
time.sleep(SAMPLE_WAIT)

# Capture multiple frames and compute median background (robust)
frames = []
print(f"Capturing {BG_FRAMES} frames for background. Stay out of frame...")
for i in range(BG_FRAMES):
    ret, f = cap.read()
    if not ret:
        continue
    f = cv2.flip(f, 1)
    frames.append(f)
if not frames:
    print("ERROR: No frames captured for background.")
    cap.release()
    exit(1)
background = np.median(np.stack(frames, axis=0), axis=0).astype(np.uint8)
print("Background captured. Put the cloak on and enter frame.")

# main loop
while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.flip(frame, 1)

    # CLAHE on V to reduce lighting sensitivity
    hsv = apply_clahe_v(frame)

    # Build mask for chosen color
    mask = build_mask_from_ranges(hsv, HSV_RANGES[CLOAK_COLOR])

    # Smooth mask and remove noise
    mask = cv2.GaussianBlur(mask, (7,7), 0)
    kernel = np.ones((5,5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=1)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=1)
    mask = cv2.dilate(mask, np.ones((3,3), np.uint8), iterations=1)

    # Optional: remove small contours (helps remove specks)
    contours, _ = cv2.findContours(mask.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    mask_clean = np.zeros_like(mask)
    min_area = 500  # tweakable: minimum contour area in pixels to keep
    for c in contours:
        if cv2.contourArea(c) > min_area:
            cv2.drawContours(mask_clean, [c], -1, 255, thickness=cv2.FILLED)
    mask = mask_clean

    # Compose final frame: background where mask, original elsewhere
    background_part = cv2.bitwise_and(background, background, mask=mask)
    mask_inv = cv2.bitwise_not(mask)
    foreground_part = cv2.bitwise_and(frame, frame, mask=mask_inv)
    output = cv2.addWeighted(background_part, 1, foreground_part, 1, 0)

    # show
    cv2.imshow("Invisibility Cloak", output)
    # cv2.imshow("Mask (debug)", mask)

    key = cv2.waitKey(1) & 0xFF
    if key == 27 or key == ord('q'):  # ESC or q to quit
        break
    elif key == ord('b'):
        # re-capture background manually if needed
        print("Recapturing background (stay out of frame)...")
        frames = []
        for i in range(BG_FRAMES):
            ret, f = cap.read()
            if not ret:
                continue
            f = cv2.flip(f, 1)
            frames.append(f)
        background = np.median(np.stack(frames, axis=0), axis=0).astype(np.uint8)
        print("Background updated.")

cap.release()
cv2.destroyAllWindows()
