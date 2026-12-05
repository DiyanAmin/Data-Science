from diyanLib.imports.cv import *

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
            filtered_image[:,:,2] = cv2.add(filtered_image[:,:2],1)

        elif ft=='ibt':
            filtered_image[:,:,2] = cv2.subtract(filtered_image[:,:,0],1)
    except ValueError:
        pass

    return filtered_image

filter_type = 'org'

print('Press the following keys to apply filters')
print('r - Red tint')
print('b - Blue tint')
print('g - Green tint')
print('w - Increase Red Intensity')
print('s - Decrease Blue Intensity')
print('q - Quit')

while True:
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
        break

cv2.destroyAllWindows()