from diyanLib.imports.cv import *

image = cv2.imread('colorpic.jpg')

image_rgb = cv2.cvtColor(image,b2g)

height,width,_ = image.shape

rect1_width,rect1_height = 150,150
top_left1 = (20,20)
bottom_right1 = (top_left1[0]+rect1_width,top_left1[1]+rect1_height)
cv2.rectangle(image_rgb,top_left1,bottom_right1,(0,255,255),3)

rect2_width,rect2_height = 200,150
top_left2 = (width-rect2_height-20,height-rect2_height-20)
bottom_right2 = (top_left2[0]+rect2_width,top_left2[1]+rect2_height)
cv2.rectangle(image_rgb,top_left2,bottom_right2,(255,0,255),3)

center1 = (
    top_left1[0]+rect1_width//2,
    top_left1[1]+rect1_height//2
)

center2 = (
    top_left2[0]+rect2_width//2,
    top_left2[1]+rect2_height//2
)

cv2.circle(image_rgb,center1,15,(0,255,0),-1)
cv2.circle(image_rgb,center2,15,(0,255,0),-1)

cv2.line(image_rgb,center1,center2,(0,255,0),3)
font = cv2.FONT_HERSHEY_SIMPLEX

line = cv2.LINE_AA
s = .7
ss = 0.6
c = (255,255,255)
cc = (0,255,0)

cv2.putText(image_rgb,'Region 1',(top_left1[0],top_left1[1]-10),font,s,c,2,line)
cv2.putText(image_rgb,'Region 2',(top_left2[0],top_left2[1]-10),font,s,c,2,line)
cv2.putText(image_rgb,'Center 1',(center1[0]-40,center1[1]+40),font,ss,cc,2,line)
cv2.putText(image_rgb,'Center 2',(center2[0]-40,center2[1]+40),font,ss,cc,line)

ars = (width-50,20)
ae = (width-50,height-20)
c = (255,255,0)

cv2.arrowedLine(image_rgb,ars,ae,c,3,tipLength=.05)
cv2.arrowedLine(image_rgb,ae,ars,c,3,tipLength=.05)

height_label_position = (ars[0]-150,(ars[1]+ae[1])//2)
cv2.putText(image_rgb,f'Height: {height}px',height_label_position,font,.8,c,2,line)

cv2_imshow(image_rgb)