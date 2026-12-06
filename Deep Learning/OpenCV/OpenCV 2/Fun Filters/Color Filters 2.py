# Real-Time Color Filter Application with Adjustable Parameters

# Outline:

# Extend the real-time color filter application
# by adding new features, such as adjusting the 
# intensity of each color channel dynamically, experimenting
# with custom key presses, and saving images with applied filters.

from diyanLib.imports.cv import *
from time import sleep

image = cv2.imread('colorpic.jpg')

def acf(ft):
    filtered_image = image.copy()

    try:
        if ft=='rt':
            filtered_image[:,:,1] = 0
            filtered_image[:,:,0] = 0

        elif ft=='bt':
            filtered_image[:,:,1] = 0
            filtered_image[:,:,2] = 0

        elif ft=='gt':
            filtered_image[:,:,0] = 0
            filtered_image[:,:,2] = 0

        elif ft=='irt':
            filtered_image[:,:,2] = cv2.add(filtered_image[:,:2],10)

        elif ft=='ibt':
            filtered_image[:,:,2] = cv2.subtract(filtered_image[:,:,0],10)

    except ValueError:
        pass

    return filtered_image

filter_type = 'org'
color = 'org'

print('Press the following keys to apply filters')
print('r - Red tint')
print('b - Blue tint')
print('g - Green tint')
print('w - Increase Red Intensity')
print('s - Decrease Blue Intensity')
print('y - Color Show')
print('q - Quit')

def color_show():
    while True:
        global color
        img = acf(color)
        cv2.imshow('Color Show',img)

        if color=='org':
            color= 'rt'
        elif color=='rt':
            color='bt'
        elif color=='bt':
            color = 'gt'
        elif color=='gt':
            color = 'rt'

        sleep(.5)

    main()

def main():
    while True:
        global filter_type
        filterered_image = acf(filter_type)

        cv2.imshow('Filtered Image',filterered_image)

        key = cv2.waitKey(0) & 0xFF
        key  = chr(key)

        if key=='r':
            filter_type = 'rt'
        elif key=='b':
            filter_type = 'bt'
        elif key=='g':
            filter_type = 'gt'
        elif key=='w':
            filter_type = 'irt'
        elif key=='s':
            filter_type = 'ibt'
        elif key=='q':
            print('Exiting..')
            return
        elif key=='y':
            print('Starting Color Show... q to stop')
            cv2.destroyWindow('Filtered Image')
            break

    color_show()
main()

cv2.destroyAllWindows()