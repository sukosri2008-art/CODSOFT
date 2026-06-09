import cv2
face=cv2.CascadeClassifier(cv2.data.haarcascades+ "haarcascade_frontalface_default.xml"
                           )
cam=cv2.VideoCapture(0)
while True:
   _,img=cam.read()
   gray_color=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
   faces=face.detectMultiScale(gray_color,scaleFactor=1.1,minNeighbors=5)
   for(x,y,w,h) in faces:
       cv2.rectangle(img,(x,y),(x+w,y+h),(23,45,67),2)
       cv2.putText(img,"FACE",(x,y-10),cv2.FONT_HERSHEY_SIMPLEX,0.8,(0,255,0),2)
       cv2.imshow("FACE DETECTION",img)
       if(cv2.waitKey(20)  ==ord ('q' )):
           break
cam.release()
cv2.destroyAllWindows()
