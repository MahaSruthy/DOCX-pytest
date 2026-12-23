# Employee Policy DOCX Document Loading & Testing

## Project Overview

This project demonstrates how to extract text from an Employee Policy document in DOCX format using Python and validate the extracted content using Pytest.

The project contains an employee policy document with different sections such as workplace discipline, attendance, leave policy, professional behaviour, security, teamwork, working hours, and employee responsibilities.

## Technologies Used

- Python
- Pytest
- python-docx
- VS Code

## Project Structure

```text
DOCX_Test/
│
├── app.py
├── test.py
├── employee_policy.docx
└── README.md
```

## Implementation

### 1. Text Extraction (app.py)

- Imported the Document class from the python-docx library.
- Created an `extract_text()` function.
- Opened the DOCX file using the Document class.
- Extracted text from each paragraph using a for loop.
- Returned the extracted text.

### 2. Test Cases (test.py)

Implemented 10 test cases using Pytest.

| No. | Test Case | Description |
|---|---|---|
| 1 | test_docx_loading | Checks whether the expected sentence exists. |
| 2 | test_docx_not_empty | Checks whether extracted text is not empty. |
| 3 | test_docx_contains_employee | Checks whether Employees is present. |
| 4 | test_docx_contains_discipline | Checks whether discipline is present. |
| 5 | test_docx_returns_string | Checks whether the output is a string. |
| 6 | test_attendance_policy | Checks attendance policy content. |
| 7 | test_leave_policy | Checks leave policy content. |
| 8 | test_security_policy | Checks confidential information content. |
| 9 | test_teamwork | Checks teamwork content. |
| 10 | test_working_hours | Checks working hours information. |

## Employee Policy Document Sections

The DOCX document contains 8 sections:

1. Workplace Discipline
2. Attendance Policy
3. Leave Policy
4. Professional Behaviour
5. Security Policy
6. Teamwork
7. Working Hours
8. Employee Responsibilities

## Installation

Install the required Python packages:

```bash
pip install python-docx pytest
```

## Run the Tests

Execute the following command in the terminal:

```bash
python -m pytest test.py -v
```

## Expected Test Results

All 10 test cases should pass successfully.

```text
test.py::test_docx_loading PASSED
test.py::test_docx_not_empty PASSED
test.py::test_docx_contains_employee PASSED
test.py::test_docx_contains_discipline PASSED
test.py::test_docx_returns_string PASSED
test.py::test_attendance_policy PASSED
test.py::test_leave_policy PASSED
test.py::test_security_policy PASSED
test.py::test_teamwork PASSED
test.py::test_working_hours PASSED

10 passed
```

## Learning Outcomes

- Learned to read and extract text from DOCX documents.
- Understood how to use the python-docx library.
- Practiced writing test cases using Pytest.
- Learned to validate document content using assertions.
- Tested different employee policy sections.
- Understood how to check Python data types.

## Author

**Maha Sruthy K N**

Computer Science and Engineering Student
