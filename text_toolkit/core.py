"""Core text-processing operations."""

from collections import Counter
from dataclasses import dataclass
import re
import unicodedata
from typing import Iterable


_WORD_RE = re.compile(r"\b[\w']+\b", re.UNICODE)
_EMAIL_RE = re.compile(
    r"(?<![\w.+-])[\w.+-]+@(?:[\w-]+\.)+[A-Za-z]{2,}(?![\w-]|\.(?=[A-Za-z]))"
)
_PHONE_RE = re.compile(r"(?<!\w)(?:\+?84|0)(?:[ .-]?\d){8,9}(?!\w)")
_HORIZONTAL_WHITESPACE_RE = re.compile(r"[^\S\r\n]+")


@dataclass(frozen=True)
class TextStats:
    lines: int
    words: int
    characters: int
    top_words: tuple[tuple[str, int], ...]


class TextProcessor:
    """Analyze and transform text without loading whole files into memory."""

    @staticmethod
    def analyze(lines: Iterable[str], top_n: int = 10) -> TextStats:
        if top_n < 0:
            raise ValueError("top_n must be zero or greater")

        line_count = 0
        character_count = 0
        word_counts: Counter[str] = Counter()

        for line in lines:
            content, _ = TextProcessor._split_line_ending(line)
            normalized = unicodedata.normalize("NFC", content).casefold()
            tokens = _WORD_RE.findall(normalized)
            line_count += 1
            character_count += len(content)
            word_counts.update(tokens)

        return TextStats(
            lines=line_count,
            words=sum(word_counts.values()),
            characters=character_count,
            top_words=tuple(word_counts.most_common(top_n)),
        )

    @staticmethod
    def clean_lines(lines: Iterable[str]) -> Iterable[str]:
        for line in lines:
            content, ending = TextProcessor._split_line_ending(line)
            normalized = unicodedata.normalize("NFC", content)
            cleaned = _HORIZONTAL_WHITESPACE_RE.sub(" ", normalized).strip()
            yield cleaned + ending

    @staticmethod
    def extract_emails(lines: Iterable[str]) -> list[str]:
        found: dict[str, str] = {}
        for line in lines:
            for match in _EMAIL_RE.finditer(line):
                found.setdefault(match.group().casefold(), match.group())
        return list(found.values())

    @staticmethod
    def extract_phones(lines: Iterable[str]) -> list[str]:
        found: dict[str, str] = {}
        for line in lines:
            for match in _PHONE_RE.finditer(line):
                digits = re.sub(r"\D", "", match.group())
                if len(digits) == 10 and digits.startswith("0"):
                    normalized = "+84" + digits[1:]
                elif len(digits) == 11 and digits.startswith("84"):
                    normalized = "+" + digits
                else:
                    continue
                found.setdefault(normalized, normalized)
        return list(found.values())

    @staticmethod
    def _split_line_ending(line: str) -> tuple[str, str]:
        if line.endswith("\r\n"):
            return line[:-2], "\r\n"
        if line.endswith(("\n", "\r")):
            return line[:-1], line[-1:]
        return line, ""
