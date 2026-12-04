# AI Car Inspection System

**AI-Based Damage and Fault Detection**\
Final-year ENTC project

The AI Car Inspection System is a preliminary vehicle-inspection
application that combines image-based external damage detection with
report-based analysis of vehicle vibration and sound information. The
two modules produce findings that are combined into a digital inspection
report.

> **Project status:** This README describes the current project plan and
> proposed software structure. It does not imply that every module has
> been implemented, tested, or validated on a real vehicle.

## 1. Project objectives

-   Detect visible vehicle-body damage from photographs.
-   Identify three target damage categories: **dent**, **scratch**, and
    **crack**.
-   Analyse supplied vehicle vibration reports.
-   Analyse supplied vehicle sound reports.
-   Combine findings from both modules into one inspection result.
-   Generate a digital inspection report for review.

The system is intended as a preliminary screening aid. It is not a
replacement for a qualified mechanic's inspection or a definitive
vehicle diagnosis.

## 2. System architecture

``` text
                         AI CAR INSPECTION SYSTEM
                                    |
                 +------------------+------------------+
                 |                                     |
          MODULE 1: VISION                    MODULE 2: REPORT ANALYSIS
                 |                                     |
          Vehicle photographs                 Vibration reports
                 |                             Sound reports
          Image preprocessing                         |
                 |                           File/data extraction
          YOLO damage detection                       |
                 |                           Preprocessing/features
       Dent / Scratch / Crack                         |
                 |                           AI / rule-based analysis
                 |                                     |
                 +------------------+------------------+
                                    |
                           DATA INTEGRATION
                                    |
                        DIGITAL INSPECTION REPORT
```

### Module 1 --- External damage detection

Module 1 uses a YOLO object-detection model to identify visible damage
in vehicle images.

**Target classes**

    Class ID Class
  ---------- ---------
           0 dent
           1 scratch
           2 crack

Expected detection output:

-   Damage class
-   Bounding-box coordinates
-   Confidence score
-   Image containing the detected region

The initial dataset plan is to evaluate the CarDD (Car Damage Detection)
dataset. The original CarDD dataset includes additional damage
categories, so annotations must be filtered and class IDs remapped to
the three target classes before training.

### Module 2 --- Vibration and sound report analysis

The revised project plan uses existing **car vibration reports** and
**car sound reports** as inputs. It does not require live OBD-II
readings, direct MPU6050 acquisition, or live microphone acquisition in
this version of the project.

Planned processing:

1.  Upload or load a vibration or sound report.
2.  Extract text and/or numerical data from the supported file.
3.  Validate and normalise extracted fields.
4.  Extract relevant features where the source contains suitable
    numerical data.
5.  Apply an appropriate classifier or rule-based analysis.
6.  Produce a preliminary assessment with the source report and
    extracted findings retained for traceability.

The exact algorithms and supported report formats must be finalised
after representative sample reports are inspected. A text-only report
cannot be treated as raw sensor data or audio.

### Integration and reporting

The integration layer combines the outputs from Module 1 and Module 2
into a common inspection record. The report should distinguish between:

-   Computer-vision predictions
-   Findings explicitly stated in source reports
-   Algorithm-generated anomaly indications

Do not present a model prediction or report-derived indication as a
confirmed mechanical diagnosis.

## 3. Proposed technology stack

The following is a proposed implementation stack, not a claim that all
components are already implemented.

  -----------------------------------------------------------------------
  Area                    Proposed technology     Purpose
  ----------------------- ----------------------- -----------------------
  Programming language    Python                  Core application

  Object detection        Ultralytics YOLO        External damage
                                                  detection

  Image processing        OpenCV                  Image loading and
                                                  preprocessing

  Numerical processing    NumPy, Pandas, SciPy    Data processing and
                                                  feature extraction

  Report extraction       PDF/CSV/XLSX parsing    Read supplied reports
                          libraries               

  Backend API             FastAPI                 Connect application
                                                  modules

  Frontend                React                   Web interface
                          (optional/planned)      

  Database                SQLite                  Inspection records

  PDF generation          ReportLab               Inspection reports
  -----------------------------------------------------------------------

## 4. Repository structure

A suggested project layout is:

``` text
AI_Car_Inspection/
├── README.md
├── requirements.txt
├── main.py
├── config.py
│
├── modules/
│   ├── vision/
│   │   ├── camera.py
│   │   ├── preprocessing.py
│   │   ├── damage_detector.py
│   │   ├── model_training.py
│   │   └── weights/
│   │
│   ├── report_analysis/
│   │   ├── vibration/
│   │   │   ├── vibration_reader.py
│   │   │   ├── vibration_preprocessing.py
│   │   │   ├── vibration_features.py
│   │   │   └── vibration_classifier.py
│   │   ├── sound/
│   │   │   ├── sound_reader.py
│   │   │   ├── sound_preprocessing.py
│   │   │   ├── sound_features.py
│   │   │   └── sound_classifier.py
│   │   └── report_extractor/
│   │       ├── pdf_extractor.py
│   │       ├── csv_extractor.py
│   │       └── data_normalizer.py
│   │
│   └── integration/
│       ├── data_merger.py
│       └── inspection_manager.py
│
├── datasets/
│   ├── car_damage/
│   ├── vibration_reports/
│   └── sound_reports/
│
├── reporting/
│   ├── report_generator.py
│   └── templates/
│
├── database/
│   ├── db.py
│   └── inspection_schema.sql
│
├── dashboard/
│   └── app.py
│
├── tests/
│   ├── test_vision.py
│   ├── test_vibration.py
│   ├── test_sound.py
│   └── test_integration.py
│
└── documentation/
```

This is a target structure. Files can be added as implementation
progresses.

## 5. Module 1 dataset preparation

### Target YOLO dataset layout

``` text
CarDD_YOLO/
├── images/
│   ├── train/
│   ├── val/
│   └── test/
├── labels/
│   ├── train/
│   ├── val/
│   └── test/
└── data.yaml
```

Example `data.yaml`:

``` yaml
path: /absolute/path/to/CarDD_YOLO

train: images/train
val: images/val
test: images/test

nc: 3
names:
  0: dent
  1: scratch
  2: crack
```

**Dataset preparation checklist**

-   Obtain the dataset from an authorised source and review its licence
    and terms.
-   Inspect the original class names and annotation format.
-   Keep only dent, scratch, and crack annotations.
-   Remap original class IDs to `0`, `1`, and `2` in the order above.
-   Keep each image and its matching label file together.
-   Check bounding boxes for valid coordinates and correct class IDs.
-   Keep train, validation, and test sets separate.
-   Avoid placing near-duplicate images from the same source or vehicle
    across different splits where possible.
-   Visualise a sample of annotated images before training.
-   Record dataset provenance and any transformations performed.

Do not assume that a third-party dataset conversion has the same
contents, annotations, or licence as the official release.

## 6. Environment setup

Use Python 3.10 or 3.11 unless the selected library versions require
another supported version.

Create and activate a virtual environment:

**Windows**

``` bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux/macOS**

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

``` bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Install the appropriate PyTorch build for your operating system and GPU
from the official PyTorch installation selector if the default
installation is unsuitable.

## 7. Train the Module 1 YOLO model

The repository's `train.py` script is intended to validate the dataset
YAML and start Ultralytics training.

Example:

``` bash
python train.py --data /path/to/CarDD_YOLO/data.yaml
```

Example with a larger model and longer training:

``` bash
python train.py \
  --data /path/to/CarDD_YOLO/data.yaml \
  --model yolo11s.pt \
  --epochs 150 \
  --imgsz 640 \
  --batch 16
```

On Windows Command Prompt, enter the second example on one line or
replace the line-continuation characters with the appropriate Command
Prompt syntax.

Useful options:

  Argument       Default        Description
  -------------- -------------- ---------------------------
  `--data`       Required       Dataset YAML path
  `--model`      `yolo11n.pt`   Starting model/checkpoint
  `--epochs`     `100`          Training epochs
  `--imgsz`      `640`          Input image size
  `--batch`      `16`           Batch size
  `--device`     Auto           GPU index or `cpu`
  `--workers`    `4`            Data-loader workers
  `--patience`   `25`           Early-stopping patience

Reduce batch size if GPU memory is insufficient. Training time depends
on the model, dataset, hardware, and configuration.

Expected output from the supplied script:

``` text
runs/
└── car_damage/
    └── yolo11n_cardd/
        └── weights/
            ├── best.pt
            └── last.pt
```

The script can run test-split evaluation if a test split is configured
in `data.yaml`.

## 8. Test a trained model

Example inference using Ultralytics:

``` python
from ultralytics import YOLO

model = YOLO(
    "runs/car_damage/yolo11n_cardd/weights/best.pt"
)

results = model.predict(
    source="path/to/car_image.jpg",
    conf=0.25,
    save=True
)

for result in results:
    for box in result.boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])
        print(
            model.names[class_id],
            f"{confidence:.2%}"
        )
```

The confidence threshold is configurable. It should be selected using
validation data rather than assumed to be optimal.

## 9. Evaluation

Evaluate the model on data that was not used for training. Record
metrics overall and separately for each class.

Recommended metrics:

-   Precision
-   Recall
-   mAP@0.50
-   mAP@0.50:0.95
-   Confusion matrix
-   Per-class false positives and false negatives

Manually review predictions on clean vehicles, reflections, shadows,
panel gaps, and difficult damage examples. Do not report validation
results as real-world performance.

## 10. Development roadmap

1.  Collect and verify the Module 1 dataset.
2.  Filter and remap annotations to the three target classes.
3.  Visualise labels and validate dataset splits.
4.  Test suitable pretrained damage-detection weights.
5.  Train a reproducible baseline YOLO model.
6.  Evaluate and document per-class performance.
7.  Implement vibration-report ingestion and analysis.
8.  Implement sound-report ingestion and analysis.
9.  Integrate module outputs.
10. Build the user interface and PDF report workflow.
11. Validate the complete system with representative reports and, when
    available, real-vehicle inspections.

## 11. Limitations and responsible use

-   Model predictions depend on image quality, lighting, viewing angle,
    dataset coverage, and annotation quality.
-   A bounding box indicates an approximate damage location; it does not
    precisely measure the damaged surface.
-   Report-based vibration and sound analysis is limited by the
    information and measurement conditions recorded in each source
    report.
-   Unsupported, incomplete, or unreadable reports should be flagged
    rather than silently interpreted.
-   The application provides preliminary inspection assistance, not a
    certified roadworthiness assessment or definitive mechanical
    diagnosis.

## 12. Dataset and model licensing

Before using or redistributing any dataset, pretrained weights, source
code, or derived model, review the applicable licence and terms. Record
the source, version, licence, and any required attribution in the
project documentation. Do not assume that an open-source framework's
licence also covers the datasets or pretrained weights used with it.

## 13. Project information

**Project:** AI Car Inspection System --- AI-Based Damage and Fault
Detection\
**Project type:** Final-year ENTC project\
**Primary modules:** Computer-vision damage detection and report-based
vibration/sound analysis\
**Primary programming language:** Python

------------------------------------------------------------------------

*This README is a living document. Update the implementation status,
dependencies, dataset sources, model checkpoints, evaluation results,
and supported report formats as the project develops.*
