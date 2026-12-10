# CVIP Final Exam — Draft

Draft final examination for the Computer Vision and Image Processing course. Its scope is the camera-models material in `../CameraModels_Slides.md`.

| File | Audience | Contents |
|---|---|---|
| [`FinalExam_Paper.md`](FinalExam_Paper.md) | Students | 13 questions, 100 marks, 2 hours: conceptual (30), numeric (40), short coding (30), plus a formula sheet |
| [`FinalExam_ModelAnswers.md`](FinalExam_ModelAnswers.md) | Staff | Worked answers with the mark breakdown for each part |
| [`FinalExam_MarkingScheme.md`](FinalExam_MarkingScheme.md) | Staff | Learning-outcome map, grade bands, marking rules, common errors, moderation checklist |
| [`ColorSharpening/`](ColorSharpening/Question_ColorSharpening.md) | Students + staff | Extra 2-point question on colour image sharpening (based on mock exam Q II.2 and IP06), with a model answer and figures |
| [`verify_answers.py`](verify_answers.py) | Staff | Recomputes every numeric answer, and cross-checks with OpenCV if it is installed |

```bash
pip install numpy opencv-python   # OpenCV is optional
python verify_answers.py
```

Keep the model answers, the marking scheme and the script out of anything given to students.
