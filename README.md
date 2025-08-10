# Invisibility Cloak Project

This project demonstrates a computer vision technique to create an "invisibility cloak" effect using OpenCV and Python. The effect is achieved by detecting a specific color in the video feed and replacing it with the background, making the object appear invisible.

## Features

- Real-time video processing
- Color detection and masking
- Background replacement
- Easy to customize for different colors

## Requirements

- Python 3.x
- OpenCV (`cv2`)
- NumPy

## Installation

```bash
pip install opencv-python numpy
```

## Usage

1. Capture the background frame without the cloak.
2. Run the script and wear the cloak of the target color.
3. The cloak area will be replaced with the background, creating the invisibility effect.

```bash
python invisibility_cloak.py
```

## Customization

- Change the color range in the script to match your cloak color.
- Adjust kernel sizes for better masking.

## References

- [OpenCV Documentation](https://docs.opencv.org/)
- [Python NumPy](https://numpy.org/)

## License

This project is licensed under the MIT License.