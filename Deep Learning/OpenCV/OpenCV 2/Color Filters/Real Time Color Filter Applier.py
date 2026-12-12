from diyanLib.imports.cv import *

def apply_filter(image,ftype):
    img = image.copy()

    #BGR - 0,1,2
    if ftype == 'red tint':
        img[:,:,1] = img[:,:,0] = 0

    elif ftype == 'green tint':
        img[:,:,0] = img[:,:,2] = 0

    elif ftype == 'blue tint':
        img[:,:,1] = img[:,:,2] = 0

    elif ftype=='sobel':
        gray  = cv2.cvtColor(image,b2g)
        sx = cv2.Sobel(gray,cv2.CV_64F,1,0,ksize=3)
        sy = cv2.Sobel(gray,cv2.CV_64F,0,1,ksize=3)
        sob = cv2.bitwise_or(sx.astype('uint8'),sy.astype('uint8'))
        img = cv2.cvtColor(sob,cv2.COLOR_GRAY2BGR)

    elif ftype=='canny':
        gray  = cv2.cvtColor(image,b2g)
        can  = cv2.Canny(gray,100,200)
        img = cv2.cvtColor(can,cv2.COLOR_GRAY2BGR)

    elif ftype=='cartoon':
        gray = cv2.cvtColor(image,b2g)
        gray = cv2.medianBlur(gray,5)
        edges = cv2.adaptiveThreshold(
            gray,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,9,9
        )

        color = cv2.bilateralFilter(image,9,300,300)
        img = cv2.bitwise_and(color,color,mask=edges)

    elif ftype=='org':
        img = image

    return img

cap  = cv2.VideoCapture(0)

ftype = 'original'
keys = {
    'r':'Red Tint',
    'g':'Green Tint',
    'b':'Blue Tint',
    's':'Aluminium Foil',
    'c':'Canny Edge Dectection',
    't':'Cartoon/Median Blur',
    'e':'Revert All Changes',
    'q':'quit'
}

ftype='org'

print('Keys:')
for i in list(keys.keys()):
    print(f'\t{i}: {keys[i]}')

while True:
    ret,frame = cap.read()

    out = apply_filter(frame,ftype)
    cv2.imshow('Filtered Image',out)

    key = chr(cv2.waitKey(1) & 0xFF)

    if key=='r':
        ftype='red tint'

    elif key=='g':
        ftype='green tint'

    elif key=='b':
        ftype='blue tint'

    elif key=='s':
        ftype='sobel'

    elif key=='c':
        ftype='canny'

    elif key=='t':
        ftype='cartoon'

    elif key=='e':
        ftype='org'

    elif key=='q':
        break

cap.release()
cv2.destroyAllWindows()