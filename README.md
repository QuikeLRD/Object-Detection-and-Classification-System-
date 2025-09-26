# DetectionObject-Project

Computer vision-based object detection, classification, and diagnostics system.

This project enables the identification of objects by their shape and color using Python, OpenCV, and custom image processing algorithms. In addition to standard classification, it diagnoses the condition (“good” or “bad”) of each object by comparing its contour signature against a reference database. All detected information is automatically stored in an Excel report for traceability and control.

---

## Main Features

- **Shape identification** (rectangle, cylinder, triangle, etc.) using Hu moments.
- **Color detection** for real-time object classification.
- **Condition diagnosis** (“good” or “bad”) by comparing the object’s contour signature with a reference database of healthy objects.
- **Automatic Excel reporting** including date, time, color, type, state, and Hu confidence for every detected object.
- **Real-time visual interface** for live system overview and debugging.
- **Modular and extensible codebase**, enabling support for new object types, colors, or diagnostic methods.
- **Support for batch/lote management**, allowing grouping and tracking of objects by lots.
- **Configurable detection thresholds**, making the system adaptable to different environments and object sets.
- **Robust error handling** to minimize false positives and maximize reliability.

---

## Technologies Used

- Python 3
- OpenCV
- NumPy
- openpyxl

---

## Repository Structure

- `BaseFirma/` — Reference contour signatures for object condition diagnostics.
- `BaseHU/` — Reference Hu moments for object shape classification.
- `BaseIMA/` — Training images for custom object classes.
- `*.py` — Main detection, reporting, and utility scripts.

---

## Basic Usage

1. Real-time video capture and object detection through the camera.
2. Object classification by color and shape using Hu moments and color segmentation.
3. Condition assessment by comparing the object's signature with a reference database.
4. Results are displayed live and automatically logged to an Excel file for traceability.
5. Batch (lote) management features for industrial or laboratory workflows.

---
