"""Build the figures for the colour-image-sharpening question.

Uses the IP06 lecture recipe (Laplacian mask [[1,1,1],[1,-8,1],[1,1,1]],
cv2.filter2D, cv2.subtract) on scikit-image's public-domain 'chelsea' image.

Run:  python make_figures.py
Writes fig_question.png (for the paper) and fig_answer.png (for staff),
and prints the numbers quoted in the model answer.
"""
import cv2
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from skimage import color, data, img_as_ubyte

rgb_image = data.chelsea()                       # uint8 RGB, 300 x 451
lapmask = np.array([[1, 1, 1],
                    [1, -8, 1],
                    [1, 1, 1]], dtype=np.float32)

# (b) Lecture code applied directly to the uint8 RGB image
lap = cv2.filter2D(rgb_image, -1, lapmask, borderType=cv2.BORDER_REPLICATE)
direct = cv2.subtract(rgb_image, lap)

# (c) Same, but in float so negative Laplacian values survive, still per RGB channel
f = rgb_image.astype(np.float32)
lap_f = cv2.filter2D(f, cv2.CV_32F, lapmask, borderType=cv2.BORDER_REPLICATE)
rgb_float = np.clip(f - lap_f, 0, 255).astype(np.uint8)

# (d) Sharpen only the V channel of HSV, in float
hsv = color.rgb2hsv(rgb_image)
v = hsv[..., 2].astype(np.float32)
lap_v = cv2.filter2D(v, cv2.CV_32F, lapmask, borderType=cv2.BORDER_REPLICATE)
hsv[..., 2] = np.clip(v - lap_v, 0, 1)
v_only = img_as_ubyte(np.clip(color.hsv2rgb(hsv), 0, 1))

# ---- numbers for the model answer
print(f"Laplacian values < 0 (lost when stored as uint8): {(lap_f < 0).mean():.0%}")
print(f"Mean intensity: original {rgb_image.mean():.1f}, direct uint8 {direct.mean():.1f}")
darker = (direct.astype(int).sum(2) < rgb_image.astype(int).sum(2)).mean()
brighter = (direct.astype(int).sum(2) > rgb_image.astype(int).sum(2)).mean()
print(f"Pixels made darker: {darker:.0%}, made brighter: {brighter:.0%}")
hue0 = color.rgb2hsv(rgb_image)[..., 0]
def hue_shift(im):
    d = np.abs(color.rgb2hsv(im)[..., 0] - hue0)
    return np.minimum(d, 1 - d).mean() * 360
print(f"Mean hue shift (deg): float RGB {hue_shift(rgb_float):.1f}, V only {hue_shift(v_only):.1f}")

# ---- figures: crop around the eye so the effect is visible in print
ys, xs = slice(40, 240), slice(40, 240)
def panel(ax, im, title):
    ax.imshow(im[ys, xs], interpolation="nearest")
    ax.set_title(title, fontsize=10)
    ax.axis("off")

fig, axes = plt.subplots(1, 2, figsize=(7, 3.6))
panel(axes[0], rgb_image, "a) Original image")
panel(axes[1], direct, "b) Laplacian sharpening on RGB")
fig.tight_layout()
fig.savefig("fig_question.png", dpi=200, bbox_inches="tight")

fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.6))
panel(axes[0], direct, "b) uint8, per RGB channel")
panel(axes[1], rgb_float, "c) float, per RGB channel")
panel(axes[2], v_only, "d) float, V channel of HSV only")
fig.tight_layout()
fig.savefig("fig_answer.png", dpi=200, bbox_inches="tight")
print("wrote fig_question.png, fig_answer.png")
