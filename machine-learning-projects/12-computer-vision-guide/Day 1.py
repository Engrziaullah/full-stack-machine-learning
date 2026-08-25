import os
import cv2

#read video
image_path = os.path.join('.', 'data','Brids.jpg')

img = cv2.imread(image_path)

#write image

cv2.imread(os.path.join(',', 'data', 'brid_out.jpg'),img)

#visualize image



