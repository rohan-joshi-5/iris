from collections import deque
import cv2
import numpy as np

class BlurGate:
    """Flags a frame as blurry if its sharpness drops well below the recent sharp-frame median."""
    def __init__(self, win=30, ratio=0.5, abs_min=15.0, max_run=15):
        self.hist = deque(maxlen=win)
        self.ratio, self.abs_min, self.max_run = ratio, abs_min, max_run
        self.run = 0                      # consecutive blurry frames

    @staticmethod
    def score(frame):
        g = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        g = cv2.resize(g, (320, 240))     # fixed size so scores are comparable
        return float(cv2.Laplacian(g, cv2.CV_64F).var())

    def update(self, frame):
        s = self.score(frame)
        med = float(np.median(self.hist)) if len(self.hist) >= 5 else s
        blurry = (s < self.ratio * med) or (s < self.abs_min)
        self.run = self.run + 1 if blurry else 0
        if self.run > self.max_run:       # scene really changed (e.g. blank wall): re-learn
            self.hist.clear(); blurry = False; self.run = 0
        if not blurry:
            self.hist.append(s)
        return s, blurry
