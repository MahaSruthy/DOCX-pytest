from app import extract_text

def test_docx_loading():
    text = extract_text("employee_policy.docx")
    assert "Employees must maintain workplace discipline." in text

def test_docx_not_empty():
    text = extract_text("employee_policy.docx")
    assert text != ""

def test_docx_contains_employee():
    text = extract_text("employee_policy.docx")
    assert "Employees" in text

def test_docx_contains_discipline():
    text = extract_text("employee_policy.docx")
    assert "discipline" in text

def test_docx_returns_string():
    text = extract_text("employee_policy.docx")
    assert isinstance(text, str)
