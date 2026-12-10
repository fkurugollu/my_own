# Computer Vision and Image Processing — Final Examination (DRAFT)

**Topic covered:** Camera Models
**Duration:** 2 hours
**Total marks:** 100
**Materials:** Non-programmable calculator. The formula sheet at the end of this paper is provided.

**Instructions to candidates**

- Answer **all** questions.
- Show all working for numeric questions; marks are awarded for method as well as the final answer.
- Give pixel coordinates to 2 decimal places unless told otherwise.
- Coding answers may be written in Python with NumPy (and OpenCV where stated). Minor syntax slips are not penalised if the intent is clear.

| Section | Type | Questions | Marks |
|---|---|---|---|
| A | Conceptual | 1 – 6 | 30 |
| B | Numeric | 7 – 10 | 40 |
| C | Short coding | 11 – 13 | 30 |

---

## Section A — Conceptual (30 marks)

**Q1. Intrinsic and extrinsic parameters** *(6 marks)*

(a) List the five intrinsic parameters of a pinhole camera and state in one line what each represents. *(3)*

(b) State the extrinsic parameters and their number of degrees of freedom. *(1)*

(c) A camera on a tripod is (i) moved 2 m to the left, and then (ii) zoomed in. For each change, state whether the intrinsics, the extrinsics, or both change. Justify briefly. *(2)*

**Q2. Homogeneous coordinates and the projection matrix** *(5 marks)*

(a) Explain why homogeneous coordinates are used to describe perspective projection. *(2)*

(b) What does it mean that a homogeneous point is defined "up to scale"? *(1)*

(c) The matrix P = K[R | t] is 3 × 4 and therefore has 12 entries, yet a general pinhole camera has only 11 degrees of freedom. Explain the difference. *(2)*

**Q3. Loss of depth** *(4 marks)*

(a) Using the perspective projection equations, explain why the depth of a scene point cannot be recovered from a single image. *(2)*

(b) Give two different kinds of additional information that would allow metric depth or scale to be recovered. *(2)*

**Q4. Choosing a camera model** *(6 marks)*

For each scenario, name the most appropriate camera model from the course and justify your choice in one or two sentences.

(i) A 190° rear-view camera on a car, used to detect kerbs near the bumper. *(2)*

(ii) A webcam tracking a face about 1.5 m away, where the depth of the face is about 10 cm. *(2)*

(iii) An industrial inspection camera with a standard 16 mm lens, used to measure part dimensions to sub-millimetre accuracy. *(2)*

**Q5. Affine versus perspective cameras** *(4 marks)*

(a) State the property of parallel lines that holds for an affine camera but not for a perspective camera. *(2)*

(b) Explain what happens to vanishing points under an affine camera, and why. *(2)*

**Q6. Lens distortion** *(5 marks)*

(a) Distinguish between radial and tangential distortion, including the physical cause of each. *(2)*

(b) Describe barrel and pincushion distortion. For each, state the sign of k₁ that typically produces it and the type of lens on which it is usually seen. *(3)*

---

## Section B — Numeric (40 marks)

**Q7. Full projection with K[R | t]** *(15 marks)*

A camera has intrinsic matrix

```
K = | 800    0   320 |
    |   0  800   240 |
    |   0    0     1 |
```

Its extrinsics are a rotation about the camera's Y axis and a translation:

```
R = |  0.8   0   0.6 |        t = | 0 |
    |  0     1   0   |            | 0 |
    | -0.6   0   0.8 |            | 4 |
```

All lengths are in metres. Consider the world point **X**_w = (1.0, 0.5, 2.0).

(a) Compute the point in camera coordinates, **X**_c = R **X**_w + t. *(3)*

(b) Compute its normalised image coordinates (x, y) and its pixel coordinates (u, v). *(4)*

(c) Form the 3 × 4 projection matrix P = K[R | t], then use it to project the homogeneous point **X̃**_w and confirm that you obtain the same (u, v) as in (b). *(4)*

(d) Find the position of the camera centre **C** in world coordinates. Verify your answer using P. *(4)*

**Q8. Radial and tangential distortion** *(10 marks)*

Using the same K as in Q7, a lens has distortion coefficients

k₁ = −0.25, k₂ = 0.08, p₁ = 0.001, p₂ = −0.0005, k₃ = 0.

An ideal (undistorted) normalised image point is (x, y) = (0.3, −0.2).

(a) Compute r² and the radial distortion factor, then the radially distorted point (ignoring tangential terms). *(3)*

(b) Compute the tangential offsets and the fully distorted normalised point (x_d, y_d). *(3)*

(c) Convert the undistorted and distorted points to pixel coordinates and find the size of the displacement in pixels. *(2)*

(d) Is this lens showing barrel or pincushion distortion? Support your answer with numbers from (a)–(c). *(2)*

**Q9. Fisheye projection** *(8 marks)*

A wide-angle camera has f = 300 px. A scene ray makes an angle θ = 60° with the optical axis.

(a) Compute the image radius r (in pixels) predicted by: the pinhole model, the equidistant model, the stereographic model and the equisolid-angle model. *(4)*

(b) What does the pinhole model predict as θ → 90°? What does this mean for a lens with a 180° field of view? *(2)*

(c) Using your results, explain why a pinhole-plus-polynomial-distortion model gives large errors near the edges of a fisheye image. *(2)*

**Q10. Weak-perspective approximation** *(7 marks)*

A camera with f = 1000 px observes points with lateral offset X = 0.5 m.

(a) The object's points lie at depths between Z = 9.5 m and Z = 10.5 m. Using Z_avg = 10 m, compute the image coordinate x under full perspective and under weak perspective at both depth extremes, and the error in pixels and as a percentage. *(4)*

(b) Repeat for depths between 1.5 m and 2.5 m (Z_avg = 2 m), then state a rule of thumb for when weak perspective is acceptable. *(3)*

---

## Section C — Short coding (30 marks)

**Q11. Projecting points** *(10 marks)*

Write a Python/NumPy function

```python
def project_points(K, R, t, Xw):
    """K: (3,3), R: (3,3), t: (3,), Xw: (N,3) world points.
    Returns (N,2) pixel coordinates."""
```

that implements x̃ ≈ K[R | t] X̃ **without loops** over points. It must raise a `ValueError` if any point lies on or behind the camera. State what your function returns for the K, R, t and **X**_w of Q7.

**Q12. Applying a distortion model** *(10 marks)*

(a) Write a vectorised function `distort(xn, k1, k2, p1, p2, k3=0.0)` that takes an (N, 2) array of normalised image coordinates and returns the distorted normalised coordinates, using the radial + tangential model on the formula sheet. *(7)*

(b) Undistortion (mapping distorted coordinates back to ideal ones) has no closed-form solution in general. Explain why, and describe one way to compute it. *(3)*

**Q13. Camera calibration with OpenCV** *(10 marks)*

A student calibrates a camera from 15 photographs of a checkerboard with 9 × 6 inner corners and 25 mm squares:

```python
objp = np.zeros((9 * 6, 3), np.float32)
objp[:, :2] = np.mgrid[0:9, 0:6].T.reshape(-1, 2) * 0.025      # line A

objpoints, imgpoints = [], []
for fname in images:
    gray = cv2.cvtColor(cv2.imread(fname), cv2.COLOR_BGR2GRAY)
    found, corners = cv2.findChessboardCorners(gray, (9, 6))
    if found:
        objpoints.append(objp)
        imgpoints.append(corners)

rms, K, dist, rvecs, tvecs = cv2.calibrateCamera(
    objpoints, imgpoints, gray.shape[::-1], None, None)          # line B
```

(a) Explain line A. Why is the Z coordinate of every object point zero, and what are the units of the resulting parameters? *(2)*

(b) For each output of line B, say what it is and whether it is an intrinsic or an extrinsic quantity. *(3)*

(c) Write code that uses `cv2.projectPoints` to recompute the RMS reprojection error over all images. *(3)*

(d) The student reports rms = 2.8 px. Is this acceptable? Give two likely causes and one fix for each. *(2)*

---

## Formula sheet

**Pinhole projection (camera frame):** x = f·X/Z, y = f·Y/Z

**Pixel coordinates:** u = f_x·x + s·y + c_x, v = f_y·y + c_y

**Rigid transform:** **X**_c = R **X**_w + t; camera centre **C** = −Rᵀt

**Radial + tangential distortion** (normalised coordinates, r² = x² + y²):

x_d = x(1 + k₁r² + k₂r⁴ + k₃r⁶) + 2p₁xy + p₂(r² + 2x²)

y_d = y(1 + k₁r² + k₂r⁴ + k₃r⁶) + p₁(r² + 2y²) + 2p₂xy

**Fisheye projection functions** (θ = angle from optical axis):

| Model | r(θ) |
|---|---|
| Pinhole (perspective) | f·tan θ |
| Equidistant | f·θ |
| Stereographic | 2f·tan(θ/2) |
| Equisolid angle | 2f·sin(θ/2) |
| Orthographic | f·sin θ |

**Weak perspective:** x = (f / Z_avg)·X, y = (f / Z_avg)·Y

*End of paper.*
