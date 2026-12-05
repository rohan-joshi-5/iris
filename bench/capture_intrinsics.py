import cv2, os
os.makedirs("data/intrinsics", exist_ok=True)
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280); cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
n = 0
while True:
    ok, f = cap.read()
    if not ok: break
    cv2.imshow("press s to save, q to quit", f)
    k = cv2.waitKey(1) & 0xFF
    if k == ord("s"): cv2.imwrite(f"data/intrinsics/{n:02d}.jpg", f); n += 1; print("saved", n, f.shape)
    if k == ord("q"): break
#in the earlier version such as this 
#the callibration has to be done on ebvery camera device before hand to work up oii rdown towards the different focal lengths 
#curvature of different cameras