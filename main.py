import argparse
from src.image_labeler import (
    validate_image,
    upload_to_s3,
    detect_labels,
    save_results,
    show_results
)


def main():
    parser = argparse.ArgumentParser(
        description="Image Labeler using Amazon Rekognition"
    )

    parser.add_argument(
        "image",
        help="Path of the image"
    )

    parser.add_argument(
        "--mode",
        choices=["local", "aws"],
        default="local",
        help="Choose local validation or AWS image labeling"
    )

    args = parser.parse_args()

    try:
        validate_image(args.image)

        if args.mode == "local":
            print("\nLocal image validation completed.")
            print("No object labels were generated.")
            print("Use AWS mode to detect labels with Rekognition.")

        else:
            bucket, file_name = upload_to_s3(args.image)

            labels = detect_labels(bucket, file_name)

            show_results(labels)

            save_results(args.image, labels)

    except Exception as error:
        print("\nError:", error)


if __name__ == "__main__":
    main()