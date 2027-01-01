# Northstar Schema Migration Slice

**Fixture:** SYN-CLAIMS-001  
**Schema contract:** Draft 0.1.0  
**Status:** Representative subset migrated and validated; not a complete conversion of the YAML catalogue or research workspace.

## Included records

| Record type | ID | File |
|---|---|---|
| Source | F-01 | [source-F01.json](source-F01.json) |
| Source | F-02 | [source-F02.json](source-F02.json) |
| Source | F-03 | [source-F03.json](source-F03.json) |
| Resource | R-03 | [resource-R03.json](resource-R03.json) |
| Resource | R-06 | [resource-R06.json](resource-R06.json) |
| Resource | R-07 | [resource-R07.json](resource-R07.json) |
| Task | T-STUDY-03 | [task-T-STUDY-03.json](task-T-STUDY-03.json) |
| Claim | C-AI-02 | [claim-C-AI-02.json](claim-C-AI-02.json) |
| Cross-reference | X-07 | [cross-reference-X07.json](cross-reference-X07.json) |

## Validation performed

- Each of the nine instances passed its corresponding Draft 2020-12 schema.
- Task source references F-01/F-03 resolve to the migrated source records.
- Task resource references R-03/R-06/R-07 resolve to migrated resource records.
- Claim source references F-01/F-02 resolve to migrated source records.
- Cross-reference X-07 resolves its resource endpoint R-07; its component endpoint E-11 is present in the synthetic architecture entity register.
- All nine checked references resolved.

## Limits

This is a deliberately small migration slice. It does not establish a complete workspace graph, validate every relationship in the original YAML register, validate disposition history, or ratify the schema. The source IDs remain fixture-local and are not official ASTRA or review-package artifact identifiers.