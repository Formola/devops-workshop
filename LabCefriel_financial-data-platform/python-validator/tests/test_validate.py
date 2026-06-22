import pytest
import json
import os
from validate import validate_report

def create_temp_json(tmp_path, data):
    file_path = tmp_path / "test.json"
    with open(file_path, 'w') as f:
        json.dump(data, f)
    return str(file_path)

def test_valid_report(tmp_path):
    data = {
        "count": 2, "invalid_lines": 0, "total": 200.0, 
        "average": 100.0, "min": 50.0, "max": 150.0
    }
    filepath = create_temp_json(tmp_path, data)
    assert validate_report(filepath) == True


#
# unit tests for the Python validator. 
# It checks that validate_report() correctly accepts valid JSON reports and rejects invalid ones, such as reports with missing keys, 
# inconsistent values, or malformed JSON.
#

# ==========================================
# TODO_WORKSHOP: IMPLEMENT THE FOLLOWING TESTS
# ==========================================

def test_missing_keys_fails(tmp_path):
    """
    Create a JSON missing the 'invalid_lines' key.
    Assert that validate_report returns False.
    """
    data = { "count": 2, "total": 200.0, "average": 100.0, "min": 50.0, "max": 150.0 }

    file_path = create_temp_json(tmp_path, data)
    
    assert validate_report(file_path) == False

def test_min_greater_than_average_fails(tmp_path):
    """
    Create a valid JSON but set 'min' to 200 and 'average' to 100.
    Assert that validate_report returns False.
    """
    data = { "count": 2, "invalid_lines": 0, "total": 200.0, "average": 100.0, "min": 200.0, "max": 250.0 }
    file_path = create_temp_json(tmp_path, data)
    assert validate_report(file_path) == False

def test_math_inconsistency_fails(tmp_path):
    """
    Create a JSON where count=2, average=100.0, but total=500.0.
    This violates (count * average == total).
    Assert that validate_report returns False.
    """
    data = { "count": 2, "invalid_lines": 0, "total": 500.0, "average": 100.0, "min": 50.0, "max": 150.0 }
    file_path = create_temp_json(tmp_path, data)
    assert validate_report(file_path) == False

def test_malformed_json_file(tmp_path):
    """
    Create a text file that contains invalid JSON (e.g. "{ bad string ]").
    Assert that validate_report returns False and handles the exception gracefully.
    """
    file_path = tmp_path / "malformed.json"

    with open(file_path, "w", encoding="utf-8") as file:
        file.write("{ bad string ]")

    assert validate_report(str(file_path)) is False