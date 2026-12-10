# CVIP Final Examination — Marking Scheme and Learning-Outcome Map (DRAFT)

## Learning outcomes assessed

The course learning outcome in `CameraModels_Slides.md` is:

> **Identify and apply the different camera models and the various parameters involved in each model.**

To show coverage, the exam splits it into five assessable sub-outcomes:

| Code | Sub-outcome | Level |
|---|---|---|
| **LO1** | Identify the camera models (pinhole, orthographic, weak-perspective, affine, fisheye) and choose the right one for an imaging setup | Identify |
| **LO2** | Identify the intrinsic, extrinsic and distortion parameters, what they mean and how many degrees of freedom they have | Identify |
| **LO3** | Apply the pinhole projection x̃ ≈ K[R \| t] X̃ to map 3D world points to pixels | Apply |
| **LO4** | Apply lens-distortion and non-pinhole (fisheye, weak-perspective) projection models | Apply |
| **LO5** | Apply camera calibration to estimate parameters, and judge its quality | Apply |

## Question-to-outcome matrix (marks)

| Q | Topic | Type | LO1 | LO2 | LO3 | LO4 | LO5 | Total |
|---|---|---|---|---|---|---|---|---|
| 1 | Intrinsic vs extrinsic | Conceptual | | 6 | | | | 6 |
| 2 | Homogeneous coords, 11 DOF | Conceptual | | 3 | 2 | | | 5 |
| 3 | Loss of depth | Conceptual | 2 | | 2 | | | 4 |
| 4 | Choosing a model | Conceptual | 6 | | | | | 6 |
| 5 | Affine vs perspective | Conceptual | 4 | | | | | 4 |
| 6 | Barrel / pincushion | Conceptual | | 3 | | 2 | | 5 |
| 7 | K[R \| t] projection | Numeric | | | 15 | | | 15 |
| 8 | Radial + tangential distortion | Numeric | | | | 10 | | 10 |
| 9 | Fisheye projection | Numeric | 2 | | | 6 | | 8 |
| 10 | Weak perspective error | Numeric | 2 | | | 5 | | 7 |
| 11 | `project_points` | Coding | | | 10 | | | 10 |
| 12 | `distort` + undistortion | Coding | | | | 10 | | 10 |
| 13 | OpenCV calibration | Coding | | 3 | | | 7 | 10 |
| | **Total** | | **16** | **15** | **29** | **33** | **7** | **100** |

**Balance:** Identify (LO1 + LO2) = 31 %, Apply (LO3–LO5) = 69 %. By type: conceptual 30, numeric 40, coding 30.

> **Note for the setter:** LO5 (calibration) carries only 7 %, because the slides cover it on a single slide (Slide 17). If calibration was taught in a lab, consider moving marks from Q10 to a calibration question.

## Grade bands (indicative)

| Band | Marks | Typical evidence |
|---|---|---|
| Excellent | 70 – 100 | Correct K[R\|t] and distortion numerics, working vectorised code, model choices justified from the geometry |
| Good | 60 – 69 | Minor arithmetic slips; code correct apart from edge cases |
| Satisfactory | 50 – 59 | Parameters identified correctly; projection applied with some errors; partial code |
| Pass | 40 – 49 | Can name the models and parameters; limited correct application |
| Fail | < 40 | Confuses intrinsic and extrinsic; cannot apply the projection equations |

The bands follow a common UK 40 % pass mark. Adjust them to your institution's scale.

## General marking rules

1. **Error carried forward (ECF).** If a wrong value from an earlier part is used correctly later, award full method marks for the later part. Apply this especially across Q7(a) → (b) → (c) and Q8(a) → (b) → (c).
2. **Method over arithmetic.** In numeric questions, an arithmetic slip loses at most 1 mark per part when the method is clearly correct.
3. **Rounding.** Accept pixel answers within ±0.05 px of the model answer, and normalised coordinates to 4 significant figures.
4. **Code.** Mark for correctness of the algorithm, not syntax. Do not penalise `np.dot` vs `@`, a missing import, or different variable names. Penalise loops over points in Q11/Q12 only via the one "vectorised" mark.
5. **Alternative valid approaches** get full credit, e.g. building P explicitly in Q11, or Newton's method instead of fixed-point iteration in Q12(b).
6. **Conceptual answers.** Award marks for the key idea named in the model answer. Extra correct detail cannot exceed the part's maximum. Contradictory statements cancel the related mark.

## Common errors to watch for

| Q | Error | Deduction |
|---|---|---|
| 7(a) | Uses Rᵀ instead of R, or adds t before rotating | −2 (ECF thereafter) |
| 7(d) | Gives C = −t, or C = t | −2 |
| 8(b) | Swaps p₁ and p₂ in the tangential terms | −1½ |
| 8(d) | Calls k₁ < 0 pincushion | −2 |
| 9(a) | Works in degrees for the equidistant model (r = 300·60) | −1 |
| 13(b) | Calls rvecs/tvecs intrinsic | −1 |

## Moderation checklist

- [ ] All numeric answers reproduced by `python verify_answers.py`.
- [ ] Paper checked against the taught syllabus for anything not covered in lectures.
- [ ] Formula-sheet policy confirmed (fisheye functions are currently provided; remove them to test recall).
- [ ] Timing checked: about 1.2 minutes per mark for 100 marks in 2 hours.
