from codex_document_intel import parse_document

def test_parse_document():
    c = parse_document("rapport_annuel.pdf")
    assert c.result["filename"] == "rapport_annuel.pdf"
    assert c.result["pages"] > 0
    assert c.confidence > 0.9
