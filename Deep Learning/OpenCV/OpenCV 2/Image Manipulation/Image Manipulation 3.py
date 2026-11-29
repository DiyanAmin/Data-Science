import cv2
from diyanLib.imports.cv import cv2_imshow as show
from numpy import ones

#Image Manipulation Challenge
#
#Outline:
#
# Learn how to apply basic image manipulation techniques like rotation,
# cropping, and brightness adjustments, while also gaining experience
# with image transformations.

image = cv2.imread('colorpic.jpg')

(h,w) = image.shape[:2]
center = (h//2,w//2)
rotate = cv2.getRotationMatrix2D(center,90,1)
rotated_image = cv2.rotate(image,rotate)
rotated_rgb = cv2.cvtColor(rotated_image,cv2.COLOR_BGR2RGB)

show(rotated_rgb)

cropped = image[100:300,200:400]
cropped_rgb = cv2.cvtColor(cropped,cv2.COLOR_BGR2RGB)
show(cropped_rgb)

brighten = ones(image.shape,'uint8')*50
brighter = cv2.add(image,brighten)
brighter_rgb = cv2.cvtColor(brighter,cv2.COLOR_BGR2RGB)
show(brighter_rgb)