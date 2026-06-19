"""Open-access PDF fetcher."""

from __future__ import annotations

from pathlib import Path
from urllib.parse import urlparse

from researchforge.connectors.base import HTTPConnector, provenance
from researchforge.core.io import write_json


class PDFFetcher(HTTPConnector):
    allowed_hosts = {"arxiv.org", "export.arxiv.org"}

    def is_allowed(self, url: str, open_access_status: str = "unknown") -> bool:
        host = urlparse(url).netloc.lower()
        return open_access_status == "open" or any(host.endswith(allowed) for allowed in self.allowed_hosts)

    def fetch(self, root: str | Path, url: str, paper_id: str, open_access_status: str = "unknown") -> Path | None:
        if not self.is_allowed(url, open_access_status):
            return None
        project_root = Path(root)
        pdf_dir = project_root / "literature" / "pdfs"
        pdf_dir.mkdir(parents=True, exist_ok=True)
        pdf_path = pdf_dir / f"{paper_id}.pdf"
        try:
            pdf_path.write_bytes(self._fetch(url))
        except Exception:
            return None
        write_json(pdf_dir / f"{paper_id}.source.json", provenance("open_access_pdf", paper_id, url))
        return pdf_path

