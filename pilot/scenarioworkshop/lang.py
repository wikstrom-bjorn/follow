"""Språkval för intake, prompts och brief.

FOLLOW_LANG vinner. Annars följs systemspråket (LC_ALL, LC_MESSAGES, LANG),
och engelska är fallback. Statuskoderna DOK/TEAM/OKÄNT är fasta i båda.
"""
import os


def lang() -> str:
    value = os.environ.get("FOLLOW_LANG", "").strip().lower()
    if not value:
        value = (os.environ.get("LC_ALL") or os.environ.get("LC_MESSAGES")
                 or os.environ.get("LANG") or "").strip().lower()
    return "sv" if value.startswith("sv") else "en"


def tr(sv: str, en: str) -> str:
    return en if lang() == "en" else sv
