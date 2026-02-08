import re
from pathlib import Path

TRANSCRIPT_DIR = Path("transcripts")

def prepare_for_mfa(text: str) -> str:
    # 1. Replace line breaks with spaces
    text = text.replace("\r", " ").replace("\n", " ")

    # 2. Remove punctuation (keep letters and spaces only)
    text = re.sub(r"[^A-Za-z ]", "", text)

    # 3. Normalize multiple spaces
    text = re.sub(r"\s+", " ", text)

    # 4. Convert to uppercase
    text = text.upper().strip()

    return text


def main():
    for txt_file in TRANSCRIPT_DIR.glob("*.txt"):
        raw_text = txt_file.read_text(encoding="utf-8", errors="ignore")
        cleaned_text = prepare_for_mfa(raw_text)
        txt_file.write_text(cleaned_text, encoding="utf-8")
        print(f"Prepared for MFA: {txt_file.name}")


if __name__ == "__main__":
    main()
