# Enhancing Edge Detection and Filtering for Real-World Applications

# Outline:

# Build on the concepts learned in class by developing
# an application that allows users to upload images, apply edge
# detection techniques (Sobel, Canny, Laplacian), and test 
# different filtering methods (Gaussian, Median) interactively.

from diyanLib.data import json_handler
from diyanLib.imports.cv import *

image  = cv2.imread('colorpic.jpg')

print(image)