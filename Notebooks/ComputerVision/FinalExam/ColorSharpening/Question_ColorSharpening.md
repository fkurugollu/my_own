# Question — Colour Image Sharpening (DRAFT)

This question is modelled on Question II.2 of the mock final exam (smoothing a colour image with `imfilter`). The content comes from IP06 *Color Image Processing*, slides 28–30 (colour image sharpening). Like II.2, it carries **2 points** and fits Part II, *Analyze and efficiently implement the various techniques*.

---

## Question for the paper

**Question II.x** Consider the sharpening of the colour image shown in Fig. 2.x(a). Figure 2.x(b) shows the result of applying the Laplacian sharpening code below **directly to the RGB image**. *(2 points)*

```python
lapmask = np.array([[1,  1, 1],
                    [1, -8, 1],
                    [1,  1, 1]], dtype=np.float32)

lap = cv2.filter2D(rgb_image, -1, lapmask, borderType=cv2.BORDER_REPLICATE)
enhanced_image = cv2.subtract(rgb_image, lap)
```

![Figure 2.x Colour image sharpening with a Laplacian filter](fig_question.png)

*Figure 2.x Colour image sharpening with a Laplacian filter. a) Original image, b) Laplacian sharpening on RGB.*

a) Explain the problem observed in the result and discuss the underlying reason for it. *(1 point)*

b) How can you avoid this problem? *(1 point)*

---

## Model answer (staff only)

### a) Problem and reason *(1 point)*

**Observed.** The image is not sharpened evenly. Edges and fur get heavy **dark outlines and dark speckle**, but nothing gets brighter: there are no bright overshoots, so the image looks darker and grainy. Small **colour speckles and fringes** also appear, e.g. in the iris and along the whiskers.

**Reasons** (½ point each):

1. **Data type / clipping.** `ddepth = -1` keeps the output as `uint8`, so the Laplacian's **negative values are clipped to 0**. About half of the Laplacian values are negative in this image (49 %), and they are lost. `cv2.subtract` also saturates at 0. So `f − ∇²f` can only darken pixels, never brighten them: 63 % of pixels become darker and 0 % brighter, and the mean intensity drops from 115 to 104.
2. **Filtering each RGB channel independently.** The R, G and B channels have different edge strengths at the same location, so each gets a different correction. This changes the R:G:B ratios, i.e. the **hue and saturation**, and produces colour fringes. Sharpening is meant to change only brightness detail, but RGB mixes intensity with colour information.

Award the full 1 point for either reason fully explained together with a correct description of the artefact. Award ½ point for a description without a reason.

### b) How to avoid it *(1 point)*

- **Compute in floating point** (½ point). Convert the image to `float32`, use `cv2.filter2D(f, cv2.CV_32F, lapmask)` so negative responses are kept, compute `f − lap` with ordinary subtraction, then clip to [0, 255] and convert back to `uint8`.
- **Sharpen only the intensity component** (½ point). Convert RGB to HSV (or HSI / YCbCr / Lab), apply the Laplacian sharpening to **V** (or I / Y / L) only, keep H and S unchanged, and convert back to RGB. Brightness detail is enhanced while hue is preserved: in this image the mean hue shift is 1.2° for V-only sharpening, against 11.5° for float RGB sharpening. This mirrors the IP06 smoothing exercise, where filtering only V left hue and saturation untouched.

Also accept, for the second ½ point, a milder sharpening (e.g. `f − c·∇²f` with c < 1, or unsharp masking), provided the answer explains that it reduces fringing.

Comparison figure for markers (not for the paper):

![Comparison of the three approaches](fig_answer.png)

*b) the code as given, c) float arithmetic but still per RGB channel: two-sided sharpening, but with colour fringes, d) float arithmetic on the V channel only: sharp, with the original colours.*

```python
# Reference fix (d): float arithmetic, V channel only
from skimage import color, img_as_ubyte
hsv = color.rgb2hsv(rgb_image)                       # float in [0, 1]
v = hsv[..., 2].astype(np.float32)
lap_v = cv2.filter2D(v, cv2.CV_32F, lapmask, borderType=cv2.BORDER_REPLICATE)
hsv[..., 2] = np.clip(v - lap_v, 0, 1)
enhanced_image = img_as_ubyte(np.clip(color.hsv2rgb(hsv), 0, 1))
```

---

## Files

- `fig_question.png`: the figure for the paper (a, b).
- `fig_answer.png`: the comparison figure for markers (b, c, d).
- `make_figures.py`: regenerates both figures and prints every number quoted above. It needs `numpy`, `opencv-python`, `scikit-image` and `matplotlib`. The image is scikit-image's public-domain `chelsea` sample. Swap in `flower.tif` from the lecture if you prefer that image.
