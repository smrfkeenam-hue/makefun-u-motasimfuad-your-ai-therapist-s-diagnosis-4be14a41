# AGENT.md — Build notes

Competition: u-motasimfuad-your-ai-therapist-s-diagnosis-4be14a41 ("Your AI Therapist's Diagnosis"), program/v1, judge z-ai/glm-5.3-flash pairwise, 3 blind rounds.

Entry: a one-line clinical diagnosis in a calm therapist's voice. The joke turns on a concrete human habit — compulsively refreshing the inbox while answering nothing — and the twist lands at the end ("the inbox will outlive him").

Files: `main.py` (stdlib only, writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline), `README.md` (linked make.fun badges to the /bounty/ page), `LICENSE` (MIT), this file.

Verified by running main.py with a fresh MAKEFUN_OUTPUT_DIR and checking the output's character count and sha256.
