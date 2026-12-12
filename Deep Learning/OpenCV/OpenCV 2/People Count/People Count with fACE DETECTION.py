from diyanLib.imports.cv import *

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_alt2.xml')
eye_cascade  = cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_eye.xml')

cap = cv2.VideoCapture(0)

while True:
    ret,frame = cap.read()

    gray  =cv2.cvtColor(frame,b2g)

    faces  = face_cascade.detectMultiScale(gray,scaleFactor=1.1,minNeighbors=5,minSize=(30,30))
    eyes = eye_cascade.detectMultiScale(gray,scaleFactor=1.1,minNeighbors=5,minSize=(30,30))

    for (x,y,w,h) in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(255,0,0),2)
        cv2.line(frame,(x,y),(x+w,y),(0,0,255),4)

    for (x,y,w,h) in eyes:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,0,255),2)

    font = cv2.FONT_HERSHEY_SIMPLEX

    cv2.putText(frame,f'People count: {len(faces)},Eyes Count: {len(eyes)}',(10,30),font,1,(255,0,0),2,cv2.LINE_AA)


    cv2.imshow('Faces',frame)

    if chr(cv2.waitKey(1) & 0xFF) == 'q':
        break

cap.release()
cv2.destroyAllWindows()