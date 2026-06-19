"""DOI validation and resolution."""

from __future__ import annotations

import re

from researchforge.connectors.crossref_client import CrossrefClient
from researchforge.connectors.base import PaperRecord


class DOIClient:
    pattern = re.compile(r"^10\.\d{4,9}/\S+$", re.IGNORECASE)

    def __init__(self):
        self.crossref = CrossrefClient()

    @classmethod
    def is_valid_doi(cls, doi: str) -> bool:
        return bool(cls.pattern.match(doi.strip()))

    def get_paper(self, doi: str) -> PaperRecord | None:
        normalized = doi.replace("https://doi.org/", "").strip()
        if not self.is_valid_doi(normalized):
            return None
        return self.crossref.get_paper(normalized)

