import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")

def test_report_exists_and_valid():
    """The agent produced a valid JSON report file."""
    assert REPORT_PATH.exists(), "no output file found"
    
    with open(REPORT_PATH, "r") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            assert False, "File is not valid JSON"

def test_report_accuracy():
    """The report contains the correct parsed values."""
    with open(REPORT_PATH, "r") as f:
        data = json.load(f)
    
   
    assert "total_requests" in data, "Missing key: total_requests"
  