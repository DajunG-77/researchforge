"""Source policy for network-capable ResearchForge operations."""

ALLOWED_SOURCE_TYPES = {
    "arxiv",
    "semantic_scholar",
    "openalex",
    "crossref",
    "doi",
    "manual",
    "local_pdf",
    "github",
}

RESTRICTED_BEHAVIOR = [
    "no paywall bypass",
    "no private scraping",
    "no credential usage beyond explicit public API tokens",
    "no hidden crawling",
    "no citation fabrication",
    "no metric fabrication",
]


def is_allowed_source(source: str) -> bool:
    return source in ALLOWED_SOURCE_TYPES

