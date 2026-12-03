import cv2
import numpy as np

def motion_blur(img, length=15, angle=0.0):
    length = max(3, int(length) | 1)                       # odd kernel size
    k = np.zeros((length, length), np.float32)
    k[length // 2, :] = 1.0
    c = (length - 1) / 2
    M = cv2.getRotationMatrix2D((c, c), angle, 1.0)
    k = cv2.warpAffine(k, M, (length, length))
    k /= k.sum()
    return cv2.filter2D(img, -1, k)

def gait_blur(img, length, rng):
    # assumption to verify on real footage: walking blur is mostly vertical (step bounce)
    angle = rng.normal(90, 25) if rng.random() < 0.6 else rng.uniform(0, 180)
    return motion_blur(img, length, angle)

def low_light(img, gain=0.3, gamma=2.0, noise=6.0, rng=None):
    rng = rng or np.random.default_rng(0)
    x = (img.astype(np.float32) / 255.0) ** gamma * gain * 255.0
    x = x + rng.normal(0, noise, img.shape)
    return np.clip(x, 0, 255).astype(np.uint8)

def fog(img, t=0.5, airlight=225):
    x = img.astype(np.float32) * t + airlight * (1 - t)
    x = cv2.GaussianBlur(x, (0, 0), 1.0)
    return np.clip(x, 0, 255).astype(np.uint8)

_rng = np.random.default_rng(42)
CONDITIONS = {
    "clean":      lambda im: im,
    "blur_low":   lambda im: gait_blur(im, 7, _rng),
    "blur_mid":   lambda im: gait_blur(im, 15, _rng),
    "blur_high":  lambda im: gait_blur(im, 25, _rng),
    "dark_low":   lambda im: low_light(im, gain=0.6),
    "dark_mid":   lambda im: low_light(im, gain=0.3),
    "dark_high":  lambda im: low_light(im, gain=0.12),
    "fog_low":    lambda im: fog(im, t=0.7),
    "fog_mid":    lambda im: fog(im, t=0.5),
    "fog_high":   lambda im: fog(im, t=0.3),
}
