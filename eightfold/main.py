import argparse
import json

from parsers.csv_reader import read_candidate
from parsers.resume_parser import parse_resume
from pipeline.transformer import merge
from utils.file_loader import load_resume


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--csv",
        required=True,
    )

    parser.add_argument(
        "--resume",
        required=True,
    )

    parser.add_argument(
        "--output",
        default="data/output.json",
    )

    args = parser.parse_args()

    try:

        csv_candidate = read_candidate(args.csv)

        resume_text = load_resume(args.resume)

        resume_candidate = parse_resume(resume_text)

        profile = merge(
            csv_candidate,
            resume_candidate,
        )

        with open(args.output, "w") as file:
            json.dump(
                profile.model_dump(mode="json"),
                file,
                indent=4,
            )

        print("Profile written to", args.output)

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()