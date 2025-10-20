import requests
import numpy as np
import cv2
url="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR6pXbdBv409t0NxF1a-cSOLUM_TCqOhWmkYg&s.jpg"
res= requests.get(url)
img_1= np.asarray(bytearray(res.content),dtype=np.uint8)
img = cv2.imdecode(img_1,cv2.IMREAD_COLOR)
if img is None:
    print("the image not found")
    exit()
gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
avg = np.mean(gray)
agv_c= np.mean(img,axis=(0,1))
if avg>180:
    result ="bright color"
elif avg<80:
    result ="dark color"
else:
    result ="normal color"
print("image:",img.shape)
print("average:",round(avg,2))
print("pridiction",result)
font = cv2.FONT_HERSHEY_SIMPLEX
cv2.putText(img,result,(20,50),font,1,(0,255,0),2)
cv2.imshow("ai image analyzer,",img)
cv2.waitKey(0)
cv2.destroyAllWindows()

