# Image Labeler using Amazon Rekognition

A simple Python project that uploads an image to Amazon S3 and uses Amazon Rekognition to detect objects and generate labels with confidence scores.

## Technologies Used

- Python
- Boto3
- Pillow
- Amazon S3
- Amazon Rekognition

## Project Features

- Validate image files.
- Upload images to an Amazon S3 bucket.
- Detect objects and labels using Amazon Rekognition.
- Display labels with confidence scores.
- Save detection results in JSON format.

## Project Structure

```text
Image-Labeler/
├── images/
├── outputs/
├── src/
│   └── image_labeler.py
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/AnamPathan2005/Image-Labeler.git
cd Image-Labeler
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Local Image Validation

Run the project in local mode:

```bash
python main.py images/sample.jpg --mode local
```

This checks the image file and displays its format and dimensions. It does not generate object labels.

## AWS Image Labeling

1. Create an S3 bucket in your AWS account.
2. Configure AWS credentials securely.
3. Copy `.env.example` to `.env`.
4. Add your AWS region and S3 bucket name to `.env`.
5. Ensure your AWS identity has permission to upload to the bucket and call Amazon Rekognition's `DetectLabels` operation.
6. Run:

```bash
python main.py images/sample.jpg --mode aws
```

Detected labels and confidence scores are saved in the `outputs` folder.

## Example Output Format

```json
{
    "image": "sample.jpg",
    "labels": [
        {
            "name": "Example label",
            "confidence": 95.5
        }
    ]
}
```

The example above illustrates the output structure; it is not a live detection result.

## Note

AWS mode requires an active AWS account, valid credentials, an accessible S3 bucket, and the required permissions. Local mode only validates images and does not perform AI-based object detection.

## Reference

This project was developed with reference to the Amazon Rekognition documentation and an existing Image Labeler project.

- [Amazon Rekognition DetectLabels](https://docs.aws.amazon.com/rekognition/latest/dg/labels-detect-labels-image.html)
- [Boto3 Documentation](https://docs.aws.amazon.com/boto3/latest/reference/services/rekognition/client/detect_labels.html)
