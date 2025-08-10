
1. How to Use the App
Step 1 — Setup
Run the script:

bash
Copy
Edit
python invisibility_cloak.py
You will see a message:

pgsql
Copy
Edit
🪄 Invisibility Cloak Activated!
Press 'Esc' to exit the magic.
Step 2 — Choosing Your Cloak Color
In the code, find:

python
Copy
Edit
cloak_color = 'red'
Change 'red' to 'green', 'blue', 'black', or 'white' depending on your cloak color.

Step 3 — Capture Background
Stand out of the camera’s view for the first 3 seconds so it can record the background.

Lighting should be stable during this time.

Step 4 — Wear the Cloak
Step into the frame wearing your chosen cloak color.

That color will be replaced with the background — making you invisible.

Step 5 — Exit
Press the Esc key to close the app.

2. Tips for Best Lighting Adaptability
Avoid strong shadows — they can affect the color detection.

Even lighting on the cloak works best.

Avoid mixing your cloak color with similar background colors.

If the effect is not perfect, adjust the HSV ranges inside color_ranges for your color.