#!/usr/bin/env python3
"""
Test script for the Flask application.
Tests all endpoints and their expected behaviors.
"""

import requests
import sys

BASE_URL = "http://127.0.0.1:8080"


def test_echo_success():
    """Test /echo with valid message parameter"""
    print("Testing GET /echo with valid message...")
    response = requests.get(f"{BASE_URL}/echo?message=hello")
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    assert response.text == "hello", f"Expected 'hello', got '{response.text}'"
    print("✓ PASS: Echo returns correct message")


def test_echo_no_params():
    """Test /echo without message parameter"""
    print("Testing GET /echo without message parameter...")
    response = requests.get(f"{BASE_URL}/echo")
    assert response.status_code == 406, f"Expected 406, got {response.status_code}"
    print("✓ PASS: Returns 406 when message is missing")


def test_echo_extra_params():
    """Test /echo with extra parameters"""
    print("Testing GET /echo with extra parameters...")
    response = requests.get(f"{BASE_URL}/echo?message=hello&extra=param")
    assert response.status_code == 406, f"Expected 406, got {response.status_code}"
    print("✓ PASS: Returns 406 when extra parameters present")


def test_echo_wrong_method():
    """Test /echo with POST method"""
    print("Testing POST /echo (wrong method)...")
    response = requests.post(f"{BASE_URL}/echo")
    assert response.status_code == 405, f"Expected 405, got {response.status_code}"
    print("✓ PASS: Returns 405 for POST method")


def test_set_banner_success():
    """Test /set_banner with valid authentication"""
    print("Testing POST /set_banner with valid auth...")
    headers = {"admin-auth": "1234"}
    data = {"banner": "TestBanner"}
    response = requests.post(f"{BASE_URL}/set_banner", headers=headers, data=data)
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    print("✓ PASS: Banner set successfully")


def test_set_banner_no_auth():
    """Test /set_banner without authentication"""
    print("Testing POST /set_banner without auth...")
    data = {"banner": "TestBanner"}
    response = requests.post(f"{BASE_URL}/set_banner", data=data)
    assert response.status_code == 403, f"Expected 403, got {response.status_code}"
    print("✓ PASS: Returns 403 without authentication")


def test_set_banner_wrong_auth():
    """Test /set_banner with wrong authentication"""
    print("Testing POST /set_banner with wrong auth...")
    headers = {"admin-auth": "wrong"}
    data = {"banner": "TestBanner"}
    response = requests.post(f"{BASE_URL}/set_banner", headers=headers, data=data)
    assert response.status_code == 403, f"Expected 403, got {response.status_code}"
    print("✓ PASS: Returns 403 with wrong authentication")


def test_set_banner_wrong_method():
    """Test /set_banner with GET method"""
    print("Testing GET /set_banner (wrong method)...")
    response = requests.get(f"{BASE_URL}/set_banner")
    assert response.status_code == 405, f"Expected 405, got {response.status_code}"
    print("✓ PASS: Returns 405 for GET method")


def test_banner_in_echo():
    """Test that banner appears in /echo response headers"""
    print("Testing banner in /echo response...")
    # First set a banner
    headers = {"admin-auth": "1234"}
    data = {"banner": "MyTestBanner"}
    requests.post(f"{BASE_URL}/set_banner", headers=headers, data=data)

    # Then check if it appears in echo
    response = requests.get(f"{BASE_URL}/echo?message=test")
    assert "banner" in response.headers, "Banner header not found in response"
    assert response.headers["banner"] == "MyTestBanner", \
        f"Expected 'MyTestBanner', got '{response.headers['banner']}'"
    print("✓ PASS: Banner appears in echo response headers")


def main():
    """Run all tests"""
    tests = [
        test_echo_success,
        test_echo_no_params,
        test_echo_extra_params,
        test_echo_wrong_method,
        test_set_banner_success,
        test_set_banner_no_auth,
        test_set_banner_wrong_auth,
        test_set_banner_wrong_method,
        test_banner_in_echo,
    ]

    print(f"\nRunning {len(tests)} tests...\n")

    failed = 0
    for test in tests:
        try:
            test()
        except AssertionError as e:
            print(f"✗ FAIL: {e}")
            failed += 1
        except requests.exceptions.ConnectionError:
            print("✗ ERROR: Cannot connect to server. Is it running?")
            sys.exit(1)
        except Exception as e:
            print(f"✗ ERROR: {e}")
            failed += 1

    print(f"\n{'='*50}")
    print(f"Tests completed: {len(tests) - failed}/{len(tests)} passed")
    print(f"{'='*50}\n")

    if failed > 0:
        sys.exit(1)
    else:
        print("All tests passed! ✓")
        sys.exit(0)


if __name__ == "__main__":
    main()
