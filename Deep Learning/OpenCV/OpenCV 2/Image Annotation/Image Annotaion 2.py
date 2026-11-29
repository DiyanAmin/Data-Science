# Annotating Image Width

# Outline:

# Learn how to apply annotation techniques
# to measure and visualize image width using 
# bi-directional arrows. 

# This project reinforces the concepts of drawing geometric shapes, 
# adding annotations, and understanding dimensions in images.

from diyanLib.imports.cv import *

image = cv2.imread('colorpic.jpg')
image_rgb = cv2.cvtColor(image,b2r)

width,height,_ = image.shape
width-=50
height-=50

end = (30,10)
start = (width-1000,height-1000)
c = (0,255,0)

cv2.arrowedLine(image_rgb,start,end,c,10,tipLength=.05)

cv2_imshow(image_rgb)