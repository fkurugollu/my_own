# CVIP Final Examination — Model Answers (DRAFT, staff only)

Marks in square brackets show where each mark is earned. Every numeric answer below is reproduced by [`verify_answers.py`](verify_answers.py), which also cross-checks Q7, Q8 and Q13 against OpenCV.

---

## Section A — Conceptual

### Q1 (6)

(a) [3: ½ each for any five correct parameters + ½ for clear meanings]
- f_x, f_y: focal length expressed in pixels along the x and y axes (they differ if pixels are not square).
- c_x, c_y: principal point, where the optical axis meets the image plane.
- s: skew, non-zero only if the image axes are not perpendicular (≈ 0 for modern sensors).

(b) [1] Rotation R (3 DOF) and translation t (3 DOF): 6 DOF in total, describing the camera's pose in the world.

(c) [1 each]
- (i) Moving the camera changes only the **extrinsics** (t, and R if it also turns); the lens and sensor are unchanged.
- (ii) Zooming changes the **intrinsics** (f_x, f_y, and usually the principal point and distortion slightly); the pose is unchanged.

### Q2 (5)

(a) [2] Perspective projection divides by Z, which is non-linear in Cartesian coordinates. In homogeneous coordinates the division is postponed to the final normalisation, so the whole projection becomes a single linear map x̃ ≈ P X̃. Matrices can then be composed (K, R, t) and the tools of linear algebra used.

(b) [1] (x, y, w) and (λx, λy, λw) for any λ ≠ 0 represent the same point; the Cartesian point is (x/w, y/w).

(c) [2] Because P acts on homogeneous points, P and λP produce the same image for every λ ≠ 0. One of the 12 entries is therefore a free overall scale, leaving 11 DOF, which matches 5 intrinsic + 6 extrinsic.

### Q3 (4)

(a) [2] x = fX/Z and y = fY/Z depend only on the ratios X/Z and Y/Z. Every point (λX, λY, λZ) along the same ray projects to the same pixel, so Z cannot be recovered from one image.

(b) [1 each, any two]
- A second view with a known baseline (stereo or calibrated motion), giving triangulation.
- An object of known size in the scene.
- A depth sensor (LiDAR, time-of-flight, structured light).
- A known ground plane together with the camera height.
- Learned monocular depth priors (accept, with the comment that scale is still ambiguous without calibration).

### Q4 (6) [1 for the model + 1 for the justification, each part]

(i) **Fisheye model** (e.g. equidistant or Kannala–Brandt). A 190° FOV exceeds 180°, so the pinhole model cannot represent it at all (tan θ is undefined at 90°).

(ii) **Weak perspective**. Depth variation (0.1 m) is small compared with the distance (1.5 m), about 7 %, so a single average scale f/Z_avg is a good approximation and simplifies tracking.

(iii) **Pinhole + lens distortion** (radial + tangential). A normal-FOV lens follows perspective projection, but sub-millimetre measurement needs residual distortion modelled and removed, so it must be calibrated.

### Q5 (4)

(a) [2] Under an affine camera, parallel 3D lines project to **parallel** image lines. Under a perspective camera they generally converge.

(b) [2] Vanishing points move to **infinity** (they do not exist in the finite image). An affine camera has no perspective division (the last row of P is (0, 0, 0, 1)), so the image of a line direction does not depend on depth, and parallel lines never meet.

### Q6 (5)

(a) [2] Radial distortion is symmetric about the principal point and comes from lens curvature: magnification varies with distance from the centre. Tangential distortion comes from the lens not being exactly parallel to or centred on the sensor (decentring / misalignment).

(b) [3: 1 per distortion type with sign, 1 for lens types]
- **Barrel**: magnification decreases with radius, so straight lines bow outwards. Typically k₁ < 0. Seen on wide-angle lenses.
- **Pincushion**: magnification increases with radius, so lines bow inwards. Typically k₁ > 0. Seen on telephoto lenses.

---

## Section B — Numeric

### Q7 (15)

(a) [3: 1 for method, 2 for the vector]

R **X**_w = (0.8·1 + 0.6·2, 0.5, −0.6·1 + 0.8·2) = (2.0, 0.5, 1.0)

**X**_c = (2.0, 0.5, 1.0) + (0, 0, 4) = **(2.0, 0.5, 5.0)**

(b) [4: 2 for normalised, 2 for pixel]

(x, y) = (2.0/5, 0.5/5) = **(0.4, 0.1)**

u = 800·0.4 + 320 = **640**, v = 800·0.1 + 240 = **320**

(c) [4: 2 for P, 2 for the check]

```
P = K[R | t] = |  448     0   736   1280 |
               | -144   800   192    960 |
               | -0.6     0   0.8      4 |
```

P (1, 0.5, 2, 1)ᵀ = (3200, 1600, 5)ᵀ, so (u, v) = (3200/5, 1600/5) = (640, 320). ✓

(d) [4: 2 for C, 2 for verification]

**C** = −Rᵀt. Rᵀt = (−0.6·4, 0, 0.8·4) = (−2.4, 0, 3.2), so **C = (2.4, 0, −3.2)**.

Check: P (2.4, 0, −3.2, 1)ᵀ = (0, 0, 0)ᵀ. The camera centre is the null space of P. ✓

### Q8 (10)

(a) [3] r² = 0.09 + 0.04 = **0.13**. Radial factor = 1 − 0.25·0.13 + 0.08·0.13² = 1 − 0.0325 + 0.001352 = **0.968852**.
Radially distorted point = (0.2906556, −0.1937704) ≈ **(0.29066, −0.19377)**.

(b) [3]
- Δx = 2p₁xy + p₂(r² + 2x²) = 2(0.001)(0.3)(−0.2) + (−0.0005)(0.13 + 0.18) = −0.00012 − 0.000155 = **−0.000275**
- Δy = p₁(r² + 2y²) + 2p₂xy = 0.001(0.13 + 0.08) + 2(−0.0005)(0.3)(−0.2) = 0.00021 + 0.00006 = **0.00027**

(x_d, y_d) = **(0.29038, −0.19350)**

(c) [2] Undistorted pixel: (800·0.3 + 320, 800·(−0.2) + 240) = **(560, 80)**.
Distorted pixel: **(552.30, 85.20)**. Displacement = (−7.70, 5.20) px, magnitude ≈ **9.29 px**.

(d) [2] **Barrel**. k₁ < 0, the radial factor is < 1, and the point moves **towards** the centre: its radius drops from 0.3606 to 0.3489 (about 3 %).

### Q9 (8)

(a) [1 each] θ = 60° = 1.0472 rad
- Pinhole: 300·tan 60° = **519.62 px**
- Equidistant: 300·1.0472 = **314.16 px**
- Stereographic: 600·tan 30° = **346.41 px**
- Equisolid: 600·sin 30° = **300.00 px**

(b) [2] tan θ → ∞, so r → ∞. Rays at or beyond 90° cannot be imaged on a finite plane, so a 180° FOV cannot be represented by a pinhole model.

(c) [2] At 60° the pinhole radius is already about 65 % larger than the fisheye models, and the gap grows without bound towards 90° (at 80°: 1701 px vs 419 px for equidistant). A low-order polynomial correction cannot bend an unbounded tan θ curve into a bounded fisheye curve, so the residual error is largest at the image edge.

### Q10 (7)

(a) [4] Weak perspective: x = (1000/10)·0.5 = **50.00 px** at both depths.
- Z = 9.5: perspective x = 500/9.5 = **52.63 px**, error −2.63 px (**5 %**)
- Z = 10.5: perspective x = 500/10.5 = **47.62 px**, error +2.38 px (**5 %**)

(b) [3: 2 for numbers, 1 for the rule] Weak: (1000/2)·0.5 = 250.00 px.
- Z = 1.5: perspective 333.33 px, error −83.33 px (**25 %**)
- Z = 2.5: perspective 200.00 px, error +50.00 px (**25 %**)

Rule of thumb: weak perspective is acceptable when the object's depth range is small compared with its distance (ΔZ / Z_avg ≲ 0.1, i.e. roughly 10:1 or more). Here 1/10 gives 5 % error and 1/2 gives 25 %. Accept any equivalent statement.

---

## Section C — Short coding

### Q11 (10)

```python
import numpy as np

def project_points(K, R, t, Xw):
    Xw = np.asarray(Xw, dtype=float)
    Xc = Xw @ R.T + t.reshape(1, 3)          # world -> camera, (N,3)
    if np.any(Xc[:, 2] <= 0):
        raise ValueError("point(s) on or behind the camera")
    x = Xc @ K.T                             # homogeneous pixels, (N,3)
    return x[:, :2] / x[:, 2:3]              # perspective division
```

For Q7's data it returns `[[640., 320.]]`.

Marking [10]:
- [3] World-to-camera transform correct (including transpose/broadcasting).
- [2] Applies K.
- [2] Correct perspective division (by the third coordinate, broadcast correctly).
- [2] Behind-camera check with `ValueError`.
- [1] No Python loop over points, and the correct output stated.

Building P = K[R|t], appending a column of ones and dividing is equally acceptable.

### Q12 (10)

(a) [7]

```python
def distort(xn, k1, k2, p1, p2, k3=0.0):
    xn = np.asarray(xn, dtype=float)
    x, y = xn[:, 0], xn[:, 1]
    r2 = x**2 + y**2
    radial = 1 + k1*r2 + k2*r2**2 + k3*r2**3
    xd = x*radial + 2*p1*x*y + p2*(r2 + 2*x**2)
    yd = y*radial + p1*(r2 + 2*y**2) + 2*p2*x*y
    return np.stack([xd, yd], axis=1)
```

- [1] r² computed.
- [2] Radial factor including k₃.
- [3] Tangential terms (1½ per coordinate; p₁ and p₂ swapped is a common error, −1½).
- [1] Vectorised, and returns (N, 2).

`distort([[0.3, -0.2]], -0.25, 0.08, 0.001, -0.0005)` gives `[[0.29038, -0.19350]]`, matching Q8.

(b) [3] The forward model is a high-order polynomial in x and y with coupled tangential terms, and inverting it means solving a polynomial system with no general closed form [1]. Solve it numerically [1]. For example, use fixed-point iteration: start with x = x_d, then repeat x ← (x_d − Δtangential(x)) / radial(x) until it converges; or use Newton's method, or a pre-computed lookup map (`cv2.undistortPoints` / `cv2.initUndistortRectifyMap`) [1].

### Q13 (10)

(a) [2] Line A builds the 3D corner coordinates in the board's own frame: a 9 × 6 grid, spaced 0.025 m apart [1]. The board is planar, so we choose its plane as Z = 0 (this is what lets Zhang's method use one homography per view). Because the spacing is in metres, the translations are in **metres**; K stays in pixels [1].

(b) [3: ½ each, ½ for the intrinsic/extrinsic labels]
- `rms`: overall RMS reprojection error in pixels (quality measure).
- `K`: 3 × 3 camera matrix (**intrinsic**).
- `dist`: distortion coefficients (k₁, k₂, p₁, p₂, k₃) (**intrinsic**).
- `rvecs`: one Rodrigues rotation vector per image (**extrinsic**).
- `tvecs`: one translation vector per image (**extrinsic**).

(c) [3]

```python
total_sq, n = 0.0, 0
for op, ip, rv, tv in zip(objpoints, imgpoints, rvecs, tvecs):
    proj, _ = cv2.projectPoints(op, rv, tv, K, dist)
    d = ip.reshape(-1, 2) - proj.reshape(-1, 2)
    total_sq += np.sum(d**2)
    n += len(d)
rms_check = np.sqrt(total_sq / n)
```

- [1] Loops over views using that view's rvec/tvec.
- [1] Calls `projectPoints` with K and dist.
- [1] Correct aggregation. The square root of the mean squared distance matches `rms`. A mean of per-image L2 norms is accepted for 2 of the 3 marks.

(d) [2] No: a good calibration is usually well below 1 px (≈ 0.1–0.5 px). [1 for any two causes with fixes, 1 for the judgement]
- Corners not refined to sub-pixel: use `cv2.cornerSubPix`.
- Wrong square size or board size, or a board that is not flat: measure it and mount it on a rigid surface.
- Motion blur or poor focus: use a faster shutter and better lighting, and remove bad images.
- Views too similar (all fronto-parallel) or not covering the corners: add tilted views and cover the whole field of view.
- Distortion model too simple for the lens: add k₃ or the rational model, or use the fisheye model.
