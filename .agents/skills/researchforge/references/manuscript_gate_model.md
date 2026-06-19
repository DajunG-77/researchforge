# Manuscript Gate Model

The manuscript gate reads audited claims. It scans source manuscript Markdown for blocked claim IDs, rejects drafts that mention unsupported claims, and writes `claim_traceability_table.csv` so every exported manuscript claim can be traced to evidence or runs.
