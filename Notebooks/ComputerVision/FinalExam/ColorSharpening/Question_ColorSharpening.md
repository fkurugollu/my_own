# Question — Colour Image Sharpening (DRAFT)

This question is modelled on Question II.2 of the mock final exam (smoothing a colour image with `imfilter`). The content comes from IP06 *Color Image Processing*: colour image sharpening (slides 28–30) and filtering only the V component (slides 24–26). Like II.2, it carries **2 points** and fits Part II, *Analyze and efficiently implement the various techniques*.

---

## Question for the paper

**Question II.x** Consider the sharpening of the colour image shown in Fig. 2.x(a). Both results use the same Laplacian mask, and in both the sharpened image is obtained by subtracting the Laplacian from the original. *(2 points)*

```
        | 1   1   1 |
w   =   | 1  -8   1 |
        | 1   1   1 |
```

- In Fig. 2.x(b), the filter is applied to each of the **R, G and B** component images separately.
- In Fig. 2.x(c), the image is converted to **HSV**, the filter is applied to the **V** component only, and the result is converted back to RGB.

![Figure 2.x Colour image sharpening in RGB and HSV](fig_question.png)

*Figure 2.x Colour image sharpening with a Laplacian filter. a) Original image, b) sharpened on R, G, B channels, c) sharpened on V channel (HSV).*

a) Compare the results in Fig. 2.x(b) and Fig. 2.x(c). Which one is better, and what problem do you observe in the other one? *(1 point)*

b) Explain the underlying reason for the difference between the two results, considering how the RGB and HSV colour spaces represent intensity and colour information. *(1 point)*

---

## Model answer (staff only)

### a) Comparison *(1 point)*

**Fig. 2.x(c), V-channel sharpening, is better** (½ point). Both images are sharpened by a similar amount, but (c) keeps the original warm brown and green colours of the fur and the eye.

**Problem in (b)** (½ point). False colours appear: coloured fringes and speckles along edges (around the iris, along the whiskers and in the fur), and whitish or washed-out halos. Overall, the colours of the image are changed, not just its detail.

Measured on this image, the mean hue shift is **11.5°** for RGB sharpening (b) against **1.2°** for V-only sharpening (c). The mean saturation change is **0.12** against **0.02**.

### b) Reason for the difference *(1 point)*

- **RGB components are correlated and each carries both brightness and colour** (½ point). The R, G and B images have different edge strengths at the same location, so the Laplacian adds a *different* correction to each channel. That changes the R : G : B ratios, and therefore the hue and saturation, which produces the colour fringes.
- **HSV separates intensity from colour** (½ point). Edges and fine detail live mainly in the brightness. Sharpening only V enhances that detail and leaves H and S untouched, so no false colours are introduced. This is the same idea as the IP06 smoothing exercise, where filtering only V left hue and saturation unchanged.

Accept the equivalent argument for HSI (I), YCbCr (Y) or Lab (L). Award ½ point for "V is brightness only" without explaining why per-channel RGB filtering changes the colours.

### Note for markers: the lecture code and `uint8`

Both figures were computed in floating point (`cv2.filter2D(..., cv2.CV_32F, ...)`, then a clip to the valid range). If students reproduce the IP06 slide 29 code as written (`ddepth = -1` on a `uint8` image, then `cv2.subtract`), the Laplacian's negative values (49 % of them here) are clipped to 0. The image can then only get darker: in this image, 63 % of pixels get darker and none get brighter. A student who raises this can be credited within part b) if the colour argument is also present, but it is not required.

```python
# Reference implementation of (c): float arithmetic, V channel only
from skimage import color, img_as_ubyte
lapmask = np.array([[1, 1, 1], [1, -8, 1], [1, 1, 1]], dtype=np.float32)
hsv = color.rgb2hsv(rgb_image)                       # float in [0, 1]
v = hsv[..., 2].astype(np.float32)
lap_v = cv2.filter2D(v, cv2.CV_32F, lapmask, borderType=cv2.BORDER_REPLICATE)
hsv[..., 2] = np.clip(v - lap_v, 0, 1)
enhanced_image = img_as_ubyte(np.clip(color.hsv2rgb(hsv), 0, 1))
```

---

## Files

- `fig_question.png`: the figure for the paper (a, b, c).
- `fig_a_original.png`, `fig_b_rgb_sharpened.png`, `fig_c_v_sharpened.png`: the same three panels as separate images (600 × 600 px, no titles).
- `make_figures.py`: regenerates the figure and prints every number quoted above. It needs `numpy`, `opencv-python`, `scikit-image` and `matplotlib`. The image is scikit-image's public-domain `chelsea` sample. Swap in `flower.tif` from the lecture if you prefer that image.
