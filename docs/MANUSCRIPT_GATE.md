# Manuscript Gate

The manuscript compiler reads audited claims and writes `manuscript/claim_traceability_table.csv`. Unsupported claims are blocked. Weak claims can appear only in limitations or future work.

The gate prevents unsupported evidence from becoming polished prose.

Before export, the gate scans manuscript source Markdown files for unsupported claim IDs. If any source draft references a blocked claim, export fails with the offending file name. The generated traceability table records only claims allowed by the audit.
