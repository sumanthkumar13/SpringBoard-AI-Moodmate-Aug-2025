import cv2

# Read an image
img = cv2.imread(r"C:\Users\suman\OneDrive - Amrita Vishwa Vidyapeetham\Desktop\pexels-neosiam-679438.jpg")   # replace with your file path

# Check if image loaded successfully
if img is None:
    print("Error: Could not read image.")
else:
    # Show the image in a window
    cv2.imshow("My Image", img)

    # Wait until a key is pressed, then close
    cv2.waitKey(0)
    cv2.destroyAllWindows()