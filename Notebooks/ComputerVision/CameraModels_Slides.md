# Camera Models — Slide Content

**Learning Outcome:** Identify and apply the different camera models and the various parameters involved in each model.

Each `---` marks a new slide. Bullets are speaker-ready content; sub-bullets are detail/derivation you can keep on the slide or move to notes.

---

## Slide 1 — Title
- Camera Models in Computer Vision
- Learning outcome: identify & apply different camera models and their parameters
- Course / module / week placeholder

---

## Slide 2 — Why Camera Models Matter
- A camera model is the mathematical rule mapping a 3D world point to a 2D image pixel
- Needed for: 3D reconstruction, SLAM/AR, stereo vision, measurement from images, calibration, undistortion
- "Garbage in, garbage out": every downstream CV task (pose estimation, structure-from-motion, AR overlay) depends on the accuracy of the camera model used

---

## Slide 3 — Roadmap
- Pinhole camera model (ideal projective camera)
- Intrinsic parameters
- Extrinsic parameters
- Full projection matrix
- Lens distortion (real lenses vs. ideal pinhole)
- Other models: orthographic, weak-perspective, affine, fisheye
- Camera calibration (how parameters are estimated)

---

## Slide 4 — The Pinhole Camera Model
- Idealized camera: light passes through a single infinitesimal point (the aperture / optical center)
- Image forms on a plane behind the center at distance = focal length *f*
- No lens, no blur, no distortion — the baseline model everything else builds on
- Diagram: 3D point P, optical center C, image plane at distance f, ray from P through C hitting the image plane

---

## Slide 5 — Perspective Projection Equations
- For a 3D point (X, Y, Z) in camera coordinates, projected onto image plane:
  - x = f · X / Z
  - y = f · Y / Z
- Key properties to highlight:
  - Division by Z → perspective effect (farther objects appear smaller)
  - Parallel lines converge to a vanishing point
  - Depth (Z) is lost in a single 2D projection — this is why single-image 3D recovery is ambiguous

---

## Slide 6 — Homogeneous Coordinates
- Why: perspective projection is non-linear in Cartesian coordinates but becomes a linear (matrix) operation in homogeneous coordinates
- 3D point: (X, Y, Z) → (X, Y, Z, 1)
- 2D point: (x, y) → (x, y, 1)
- Projection becomes: image point ≈ Projection Matrix × world point (up to scale)
- Note the "up to scale" (~) — homogeneous coordinates are defined up to a nonzero scale factor

---

## Slide 7 — Intrinsic Parameters (the Camera Matrix K)
- Intrinsic parameters describe the camera's internal geometry — independent of where the camera is in the world
- Camera matrix K:
  ```
  K = | fx   s   cx |
      |  0  fy   cy |
      |  0   0    1 |
  ```
- fx, fy: focal length in pixel units (horizontal/vertical) — accounts for non-square pixels
- cx, cy: principal point — where the optical axis meets the image plane (often near image center)
- s: skew coefficient — non-zero only if image axes aren't perpendicular (near zero in modern sensors)
- 5 intrinsic parameters total: fx, fy, cx, cy, s

---

## Slide 8 — Extrinsic Parameters
- Describe the camera's pose (position & orientation) relative to the world coordinate frame
- Rotation matrix R (3×3, 3 DOF) — camera orientation
- Translation vector t (3×1, 3 DOF) — camera position
- Together: 6 DOF — how to convert a world point to camera coordinates:
  - P_camera = R · P_world + t
- Extrinsics change if you move the camera; intrinsics don't (for a fixed lens/sensor)

---

## Slide 9 — Full Camera Projection Matrix
- Combine intrinsics and extrinsics into a single 3×4 projection matrix:
  - P = K [ R | t ]
- Maps a homogeneous 3D world point to a homogeneous 2D image point:
  - x̃_image ≈ P · X̃_world
- Total degrees of freedom: 5 (intrinsic) + 6 (extrinsic) = 11
- This is the general pinhole camera model used throughout multi-view geometry

---

## Slide 10 — Worked Numeric Example
- Give a small concrete example (fill in during lecture or as an in-class exercise):
  - fx = fy = 800 px, cx = 320, cy = 240
  - Camera at origin, looking down +Z (R = I, t = 0)
  - World point P = (0.5, 0.2, 2.0) meters
  - Compute x = fx·X/Z + cx, y = fy·Y/Z + cy
  - Show resulting pixel coordinates
- Good spot for a live/interactive calculation or a short quiz question

---

## Slide 11 — Real Lenses: Beyond the Pinhole
- Real cameras use lenses, not a pinhole → introduces:
  - Finite aperture → depth of field, blur for out-of-focus points (thin lens model)
  - Geometric distortion — straight lines in the world don't stay straight in the image
- Thin lens model parameters: focal length f, aperture/f-number, circle of confusion, depth of field
- Motivates why the pinhole model alone is insufficient for accurate real-world measurement

---

## Slide 12 — Lens Distortion Models
- Radial distortion — most common, symmetric about the principal point
  - Barrel distortion (image magnification decreases with distance from center) — typical of wide-angle lenses
  - Pincushion distortion (magnification increases with distance from center) — typical of telephoto lenses
  - Modeled with coefficients k1, k2, k3:
    - x_distorted = x(1 + k1r² + k2r⁴ + k3r⁶)
    - y_distorted = y(1 + k1r² + k2r⁴ + k3r⁶)
- Tangential distortion — from lens/sensor misalignment, modeled with p1, p2
- Full distortion model: 5 coefficients (k1, k2, p1, p2, k3), sometimes extended (k4–k6) for wide-angle/fisheye

---

## Slide 13 — Orthographic and Weak-Perspective Models
- Orthographic projection: parallel projection rays (no perspective, ignores Z)
  - x = X, y = Y (scale factor may be included)
  - Valid approximation when object depth variation is small relative to distance from camera
- Weak-perspective projection: orthographic projection + a single scale factor s = f/Z_avg
  - x = s·X, y = s·Y, using an average depth Z_avg for the whole object
- When to use: objects far from the camera with small depth variation (e.g., face tracking, some AR use cases) — simplifies math, avoids full perspective division

---

## Slide 14 — Affine Camera Model
- Generalization of orthographic/weak-perspective projection
- Linear (no perspective division) mapping from 3D to 2D:
  - image point = A · world point + b (A is 2×3, b is 2×1)
- Preserves parallelism (parallel lines in 3D remain parallel in the image) — key distinguishing property vs. perspective camera
- Useful for affine structure-from-motion algorithms (e.g., factorization method)

---

## Slide 15 — Fisheye / Wide-FOV Camera Models
- Standard perspective (pinhole) model breaks down for very wide fields of view (>~100°–180°)
- Fisheye models map angle from optical axis (θ) directly to image radius (r) using non-perspective functions, e.g.:
  - Equidistant: r = f·θ
  - Stereographic: r = 2f·tan(θ/2)
  - Equisolid angle: r = 2f·sin(θ/2)
  - Orthographic: r = f·sin(θ)
- Used in: surveillance, VR/360° capture, robotics, automotive cameras
- Requires its own distortion/calibration model (e.g., Kannala–Brandt model, OpenCV's fisheye module)

---

## Slide 16 — Comparing the Models (Summary Table)
| Model | Handles perspective? | Handles distortion? | Typical use |
|---|---|---|---|
| Pinhole (ideal) | Yes | No | Baseline geometric model |
| Pinhole + distortion | Yes | Yes | Real-world calibrated cameras |
| Orthographic | No | No | Far/flat objects, simplification |
| Weak-perspective | Approx. | No | Moderate depth variation |
| Affine | No | No | Affine SfM |
| Fisheye | Extreme, non-perspective | Yes (own model) | Wide-FOV lenses |

---

## Slide 17 — Camera Calibration (How We Find the Parameters)
- Goal: estimate intrinsics (K, distortion coefficients) and extrinsics (R, t) from images
- Classic approach: Zhang's method
  - Capture multiple images of a known planar pattern (checkerboard) at different orientations
  - Detect corner correspondences (known 3D pattern points ↔ 2D image points)
  - Solve for homographies per image, then decompose into intrinsics + extrinsics
  - Refine with nonlinear optimization (minimize reprojection error) including distortion terms
- Tools: OpenCV `cv2.calibrateCamera`, MATLAB Camera Calibrator app
- Output quality metric: mean reprojection error (pixels)

---

## Slide 18 — Putting It Together: The General Pipeline
1. Choose a camera model appropriate to the lens/FOV (pinhole+distortion, fisheye, etc.)
2. Calibrate: estimate intrinsics + distortion once per camera/lens
3. For each shot/frame: estimate extrinsics (pose) if needed (e.g., via PnP)
4. Undistort images or points before geometric analysis (stereo, SfM, measurement)
5. Use P = K[R|t] (or the distortion-aware equivalent) for projection/back-projection tasks

---

## Slide 19 — Common Pitfalls / Discussion Points
- Confusing intrinsic vs. extrinsic parameters (intrinsics are lens/sensor properties, not scene-dependent)
- Assuming zero skew/square pixels without checking — usually fine for modern sensors, but state the assumption
- Applying the pinhole model to a wide-FOV lens without a distortion or fisheye model → large errors near image edges
- Forgetting that projection loses depth — a single image cannot recover absolute scale without additional constraints

---

## Slide 20 — Recap & Learning Outcome Check
- You should now be able to:
  - Identify: pinhole, orthographic/weak-perspective, affine, and fisheye camera models, and recognize which applies to a given imaging setup
  - Apply: the intrinsic matrix K, extrinsic (R, t), the full projection matrix P = K[R|t], and distortion coefficients to map between 3D world points and 2D image points
- Suggested follow-up exercise: calibrate a real (or provided) camera with a checkerboard dataset and report K, distortion coefficients, and reprojection error

---

## Optional: Quiz / In-Class Questions
1. What are the 5 intrinsic and 6 extrinsic parameters, and which change if you only move the camera?
2. Given fx, fy, cx, cy and a 3D point, compute the projected pixel coordinates.
3. Why does perspective projection make depth unrecoverable from a single image?
4. Name a scenario where the weak-perspective approximation is valid, and one where it clearly fails.
5. Barrel vs. pincushion distortion — which coefficient sign/type causes each, and which lens types typically show each?
