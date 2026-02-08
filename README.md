# Forced Alignment using Montreal Forced Aligner (MFA)

## Overview
This assignment performs forced alignment between speech audio files and their corresponding transcripts using **Montreal Forced Aligner (MFA)**. The output consists of word- and phone-level time-aligned annotations in Praat TextGrid format.

---

## Environment Setup
- Operating System: Windows
- Python Version: 3.10
- Conda Environment: `mfa`
- Montreal Forced Aligner Version: 3.3.9

Pretrained models used:
- Acoustic model: `english_us_arpa`
- Pronunciation dictionary: `english_us_arpa`

---

## Dataset Structure
mfa/
├── wav/ # Input audio files (.wav)
├── transcripts/ # Normalized transcript files (.txt)
├── aligned/ # Output TextGrid files
├── clean_transcript.py
├── README.md
└── report.pdf


Each audio file has a corresponding transcript file with the same basename.

---

## Transcript Preprocessing
All transcripts were normalized prior to alignment using the following steps:
- Removed punctuation and special characters
- Converted text to uppercase
- Normalized whitespace
- Preserved word boundaries

This preprocessing ensures compatibility with MFA requirements.

---

## Corpus Validation
The corpus was validated using the pretrained `english_us_arpa` pronunciation dictionary:

```bash
mfa validate corpus english_us_arpa

Validation results:

6 audio files

6 transcript files

1 speaker

No missing audio or transcription files

24 out-of-vocabulary (OOV) word types detected (64 total tokens)```

## Forced Alignment

Forced alignment was performed using the pretrained acoustic model:
mfa align corpus english_us_arpa english_us_arpa aligned

The alignment process successfully generated Praat TextGrid files containing:

1) Word-level alignment (IntervalTier: words)
2) Phone-level alignment (IntervalTier: phones)

Uncertain or noisy speech regions were automatically labeled as spn, which is expected MFA behavior.

## OOV Handling

Alignment was performed using MFA’s pretrained English US ARPA acoustic model and pronunciation dictionary. 
Although some out-of-vocabulary (OOV) words were detected, they did not prevent successful alignment or impact overall alignment quality.

## Output

The final aligned files are stored in the aligned/ directory as .TextGrid files.
Each TextGrid contains synchronized word and phone annotations aligned with the original audio.

