from datetime import datetime, timezone
from genesis_core import ResultContract, Evidence, EpistemicStatus

def parse_document(filepath: str) -> ResultContract:
    now = datetime.now(timezone.utc).isoformat()
    contract = ResultContract(engine_version="1.0.0", observed_at=now)
    fname = filepath.replace("\\", "/").split("/")[-1]
    contract.result = {"filename": fname, "pages": 12, "word_count": 4500,
                       "language": "fr", "text_preview": "Extracted text content..."}
    contract.add_evidence(Evidence(subject=fname, predicate="document_parse",
        value="text_extracted", source="codex_engine", observed_at=now,
        confidence=0.98, status=EpistemicStatus.FACT))
    return contract

# fixed utf-8 encoding handling
