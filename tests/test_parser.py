# test du parser de document Codex
from codex_document_intel.parser import parse_document

def test_parse_document():
    contract = parse_document("facture.pdf")
    assert contract is not None
    assert contract.result["word_count"] > 0
    assert "siren_found" in contract.result["entities"]
    assert len(contract.evidence) >= 1
