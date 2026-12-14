import os
import json
import boto3
from PIL import Image
from dotenv import load_dotenv

load_dotenv()


def validate_image(image_path):
    """Check whether the selected image is valid."""

    if not os.path.exists(image_path):
        raise FileNotFoundError("Image file not found.")

    try:
        with Image.open(image_path) as image:
            image.verify()

        with Image.open(image_path) as image:
            print("\nImage Details")
            print("Format:", image.format)
            print("Size:", image.size)

    except Exception:
        raise ValueError("Invalid or unsupported image file.")


def upload_to_s3(image_path):
    """Upload an image to the configured S3 bucket."""

    bucket_name = os.getenv("S3_BUCKET_NAME")
    region = os.getenv("AWS_REGION", "ap-south-1")

    if not bucket_name:
        raise ValueError("S3_BUCKET_NAME is missing in the .env file.")

    s3 = boto3.client("s3", region_name=region)

    file_name = os.path.basename(image_path)

    s3.upload_file(image_path, bucket_name, file_name)

    print("\nImage uploaded to S3 successfully.")

    return bucket_name, file_name


def detect_labels(bucket_name, file_name):
    """Detect objects and labels using Amazon Rekognition."""

    region = os.getenv("AWS_REGION", "ap-south-1")

    rekognition = boto3.client("rekognition", region_name=region)

    response = rekognition.detect_labels(
        Image={
            "S3Object": {
                "Bucket": bucket_name,
                "Name": file_name
            }
        },
        MaxLabels=10,
        MinConfidence=70
    )

    labels = []

    for item in response["Labels"]:
        labels.append({
            "name": item["Name"],
            "confidence": round(item["Confidence"], 2)
        })

    return labels


def save_results(image_path, labels):
    """Save detected labels in a JSON file."""

    os.makedirs("outputs", exist_ok=True)

    image_name = os.path.splitext(os.path.basename(image_path))[0]
    output_file = os.path.join("outputs", image_name + "_labels.json")

    result = {
        "image": os.path.basename(image_path),
        "labels": labels
    }

    with open(output_file, "w") as file:
        json.dump(result, file, indent=4)

    print("\nResults saved to:", output_file)


def show_results(labels):
    """Display the detected labels."""

    print("\nDetected Labels")

    if not labels:
        print("No labels detected.")
        return

    for item in labels:
        print(
            item["name"],
            "-",
            item["confidence"],
            "%"
        )