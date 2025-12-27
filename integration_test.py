#!/usr/bin/env python3
"""
Integration test for API Security Tester
Tests actual security test methods with a real endpoint
"""

import sys
sys.path.insert(0, '/home/user/api-security-auditor')

from app import APISecurityTester


def test_all_security_methods():
    """Test all security test methods with httpbin.org"""
    print("Running integration tests with httpbin.org...\n")

    # httpbin.org is a public HTTP testing service
    tester = APISecurityTester("https://httpbin.org")

    print("1. Testing SQL Injection test...")
    result = tester.test_sql_injection("/get")
    assert 'test' in result and result['test'] == 'SQL Injection'
    assert 'passed' in result and isinstance(result['passed'], bool)
    assert 'severity' in result
    assert 'details' in result
    print(f"   ✓ SQL Injection test: {result['test']} - Passed: {result['passed']}")

    print("\n2. Testing XSS test...")
    result = tester.test_xss("/get")
    assert 'test' in result and result['test'] == 'Cross-Site Scripting (XSS)'
    assert 'passed' in result and isinstance(result['passed'], bool)
    assert 'severity' in result
    assert 'details' in result
    print(f"   ✓ XSS test: {result['test']} - Passed: {result['passed']}")

    print("\n3. Testing Authentication test...")
    result = tester.test_authentication("/get")
    assert 'test' in result and result['test'] == 'Authentication Check'
    assert 'passed' in result and isinstance(result['passed'], bool)
    assert 'severity' in result
    assert 'details' in result
    print(f"   ✓ Authentication test: {result['test']} - Passed: {result['passed']}")

    print("\n4. Testing Rate Limiting test...")
    result = tester.test_rate_limiting("/get", num_requests=5)
    assert 'test' in result and result['test'] == 'Rate Limiting'
    assert 'passed' in result and isinstance(result['passed'], bool)
    assert 'severity' in result
    assert 'details' in result
    print(f"   ✓ Rate Limiting test: {result['test']} - Passed: {result['passed']}")

    print("\n5. Testing CORS test...")
    result = tester.test_cors("/get")
    assert 'test' in result and result['test'] == 'CORS Configuration'
    assert 'passed' in result and isinstance(result['passed'], bool)
    assert 'severity' in result
    assert 'details' in result
    print(f"   ✓ CORS test: {result['test']} - Passed: {result['passed']}")

    print("\n6. Testing Sensitive Data Exposure test...")
    result = tester.test_sensitive_data_exposure("/get")
    assert 'test' in result and result['test'] == 'Sensitive Data Exposure'
    assert 'passed' in result and isinstance(result['passed'], bool)
    assert 'severity' in result
    assert 'details' in result
    print(f"   ✓ Sensitive Data Exposure test: {result['test']} - Passed: {result['passed']}")

    print("\n7. Testing run_all_tests method...")
    all_results = tester.run_all_tests("/get")
    assert isinstance(all_results, list)
    assert len(all_results) == 6, f"Expected 6 tests, got {len(all_results)}"
    print(f"   ✓ run_all_tests returned {len(all_results)} test results")

    # Verify all results have required structure
    for i, result in enumerate(all_results, 1):
        assert 'test' in result, f"Result {i} missing 'test' key"
        assert 'passed' in result, f"Result {i} missing 'passed' key"
        assert 'severity' in result, f"Result {i} missing 'severity' key"
        assert 'details' in result, f"Result {i} missing 'details' key"
        print(f"   ✓ Result {i}: {result['test']} - Structure valid")

    print("\n✅ All integration tests passed!\n")
    return True


if __name__ == "__main__":
    try:
        print("=" * 70)
        print("API Security Tester - Integration Tests")
        print("=" * 70)
        print()

        test_all_security_methods()

        print("=" * 70)
        print("All integration tests completed successfully!")
        print("=" * 70)

    except AssertionError as e:
        print(f"\n❌ Integration test failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
