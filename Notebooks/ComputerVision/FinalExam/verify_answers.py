"""Recompute every numeric model answer in the CVIP final exam.

Run:  python verify_answers.py
Needs numpy; OpenCV (opencv-python) is optional and, if present, is used
as an independent cross-check of Q7 and Q8.
"""
import numpy as np

np.set_printoptions(precision=4, suppress=True)

# ---------------------------------------------------------------- Q7
print("=== Q7: full projection P = K[R|t] ===")
K = np.array([[800.0, 0.0, 320.0],
              [0.0, 800.0, 240.0],
              [0.0, 0.0, 1.0]])
c, s = 0.8, 0.6                       # rotation about Y, theta = atan2(0.6, 0.8)
R = np.array([[c, 0.0, s],
              [0.0, 1.0, 0.0],
              [-s, 0.0, c]])
t = np.array([0.0, 0.0, 4.0])
Xw = np.array([1.0, 0.5, 2.0])

print("theta (deg) =", np.degrees(np.arctan2(s, c)))
print("R is a rotation: R^T R = I ->", np.allclose(R.T @ R, np.eye(3)),
      " det =", np.linalg.det(R))
Xc = R @ Xw + t
print("(a) X_cam =", Xc)
xn = Xc[:2] / Xc[2]
print("(b) normalised (x, y) =", xn)
uv = (K @ Xc)[:2] / Xc[2]
print("(b) pixel (u, v) =", uv)
P = K @ np.hstack([R, t[:, None]])
print("(c) P =\n", P)
xh = P @ np.append(Xw, 1.0)
print("(c) P X~ =", xh, " -> (u, v) =", xh[:2] / xh[2])
C = -R.T @ t
print("(d) camera centre C = -R^T t =", C)
print("(d) check P [C;1] = 0 ->", P @ np.append(C, 1.0))

# ---------------------------------------------------------------- Q8
print("\n=== Q8: radial + tangential distortion ===")
k1, k2, p1, p2, k3 = -0.25, 0.08, 0.001, -0.0005, 0.0
x, y = 0.3, -0.2
r2 = x * x + y * y
radial = 1 + k1 * r2 + k2 * r2**2 + k3 * r2**3
xd_rad, yd_rad = x * radial, y * radial
dx_tan = 2 * p1 * x * y + p2 * (r2 + 2 * x * x)
dy_tan = p1 * (r2 + 2 * y * y) + 2 * p2 * x * y
xd, yd = xd_rad + dx_tan, yd_rad + dy_tan
print("(a) r^2 =", r2, " radial factor =", radial)
print("(a) radial only:", (xd_rad, yd_rad))
print("(b) tangential offsets:", (dx_tan, dy_tan))
print("(b) distorted normalised:", (xd, yd))
u_und = 800 * x + 320; v_und = 800 * y + 240
u_d = 800 * xd + 320; v_d = 800 * yd + 240
print("(c) undistorted pixel:", (u_und, v_und))
print("(c) distorted pixel:", (u_d, v_d))
print("(c) displacement (px):", (u_d - u_und, v_d - v_und),
      " |d| =", np.hypot(u_d - u_und, v_d - v_und))
print("(c) radius undistorted vs distorted:", np.hypot(x, y), np.hypot(xd, yd))

# ---------------------------------------------------------------- Q9
print("\n=== Q9: fisheye projection functions, f = 300 px ===")
f = 300.0
for deg in (30, 60, 80, 90):
    th = np.radians(deg)
    pin = f * np.tan(th) if deg < 90 else float("inf")
    print(f"theta={deg:>2} deg  pinhole={pin:9.2f}  equidistant={f*th:7.2f}  "
          f"stereographic={2*f*np.tan(th/2):7.2f}  equisolid={2*f*np.sin(th/2):7.2f}  "
          f"orthographic={f*np.sin(th):7.2f}")

# ---------------------------------------------------------------- Q10
print("\n=== Q10: weak perspective vs full perspective ===")
f = 1000.0
X = 0.5
for Zs, Zavg in (((9.5, 10.5), 10.0), ((1.5, 2.5), 2.0)):
    for Z in Zs:
        persp = f * X / Z
        weak = f * X / Zavg
        print(f"Z={Z:4}  perspective x={persp:8.2f}  weak x={weak:8.2f}  "
              f"error={weak - persp:7.2f} px ({100*(weak-persp)/persp:6.2f} %)")
    print(f"  depth range / Z_avg = {(Zs[1]-Zs[0])/Zavg:.2f}")

# ---------------------------------------------------------------- Q11 / Q12 reference code
print("\n=== Q11/Q12: reference implementations ===")


def project_points(K, R, t, Xw):
    """Q11 model answer. Xw is (N, 3); returns (N, 2) pixel coordinates."""
    Xw = np.asarray(Xw, dtype=float)
    Xc = Xw @ R.T + t.reshape(1, 3)
    if np.any(Xc[:, 2] <= 0):
        raise ValueError("point(s) behind the camera")
    x = Xc @ K.T
    return x[:, :2] / x[:, 2:3]


def distort(xn, k1, k2, p1, p2, k3=0.0):
    """Q12 model answer. xn is (N, 2) normalised coordinates."""
    xn = np.asarray(xn, dtype=float)
    x, y = xn[:, 0], xn[:, 1]
    r2 = x * x + y * y
    rad = 1 + k1 * r2 + k2 * r2**2 + k3 * r2**3
    xd = x * rad + 2 * p1 * x * y + p2 * (r2 + 2 * x * x)
    yd = y * rad + p1 * (r2 + 2 * y * y) + 2 * p2 * x * y
    return np.stack([xd, yd], axis=1)


pts = np.array([[1.0, 0.5, 2.0], [0.0, 0.0, 0.0], [-1.0, 1.0, 3.0]])
print("project_points:\n", project_points(K, R, t, pts))
print("distort([[0.3,-0.2]]):", distort([[0.3, -0.2]], k1, k2, p1, p2, k3))

try:
    import cv2
    dist = np.array([k1, k2, p1, p2, k3])
    rvec, _ = cv2.Rodrigues(R)
    ocv, _ = cv2.projectPoints(pts.reshape(-1, 1, 3), rvec, t, K, None)
    assert np.allclose(ocv.reshape(-1, 2), project_points(K, R, t, pts))
    # distortion check: a camera at the origin looking at (0.3, -0.2, 1)
    ocv_d, _ = cv2.projectPoints(np.array([[[0.3, -0.2, 1.0]]]),
                                 np.zeros(3), np.zeros(3), K, dist)
    assert np.allclose(ocv_d.reshape(2), [u_d, v_d])
    print("OpenCV cross-check: Q7 and Q8 match cv2.projectPoints")

    # Q13: run the model-answer reprojection-error code on synthetic views
    print("\n=== Q13: reprojection-error code on a synthetic calibration ===")
    rng = np.random.default_rng(0)
    objp = np.zeros((9 * 6, 3), np.float32)
    objp[:, :2] = np.mgrid[0:9, 0:6].T.reshape(-1, 2) * 0.025
    objpoints, imgpoints = [], []
    for _ in range(15):
        rv = rng.uniform(-0.4, 0.4, 3)
        tv = np.array([-0.1, -0.07, 0.5]) + rng.uniform(-0.05, 0.05, 3)
        ip, _ = cv2.projectPoints(objp, rv, tv, K, dist)
        ip = ip + rng.normal(0, 0.3, ip.shape)          # 0.3 px corner noise
        objpoints.append(objp)
        imgpoints.append(ip.astype(np.float32))
    rms, K_est, dist_est, rvecs, tvecs = cv2.calibrateCamera(
        objpoints, imgpoints, (640, 480), None, None)

    # --- model answer for Q13(c) ---
    total_sq, n = 0.0, 0
    for op, ip, rv, tv in zip(objpoints, imgpoints, rvecs, tvecs):
        proj, _ = cv2.projectPoints(op, rv, tv, K_est, dist_est)
        d = ip.reshape(-1, 2) - proj.reshape(-1, 2)
        total_sq += np.sum(d ** 2)
        n += len(d)
    my_rms = np.sqrt(total_sq / n)
    # --------------------------------
    print("cv2 rms =", rms, " recomputed rms =", my_rms)
    assert abs(rms - my_rms) < 1e-3
    print("K estimated =\n", K_est)
except ImportError:
    print("OpenCV not installed: cross-check skipped")
