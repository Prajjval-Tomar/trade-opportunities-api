"""
Comprehensive test suite for Trade Opportunities API
Tests all endpoints with valid and invalid inputs
"""
import requests
import json
from datetime import datetime

BASE_URL = "http://127.0.0.1:8000"

# Color codes for terminal output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'

def print_result(test_name, passed, response=None):
    """Print formatted test result"""
    status = f"{GREEN}✓ PASSED{RESET}" if passed else f"{RED}✗ FAILED{RESET}"
    print(f"\n{BLUE}[TEST]{RESET} {test_name}")
    print(f"Status: {status}")
    if response:
        print(f"Status Code: {response.status_code}")
        try:
            print(f"Response: {json.dumps(response.json(), indent=2)}")
        except:
            print(f"Response: {response.text}")


# 1. TEST ROOT ENDPOINT
def test_root_endpoint():
    try:
        response = requests.get(f"{BASE_URL}/")
        
        data = response.json()
        
        # Verify response structure
        required_fields = ["message", "version", "description", "endpoints"]
        has_all_fields = all(field in data for field in required_fields)
        
        passed = response.status_code == 200 and has_all_fields
        print_result("Root Endpoint (GET /)", passed, response)
        
        return passed
    except Exception as e:
        print_result("Root Endpoint (GET /)", False)
        print(f"Error: {e}")
        return False

# 2. TEST HEALTH ENDPOINT
def test_health_endpoint():
    """Test GET /health - Health check"""
    try:
        response = requests.get(f"{BASE_URL}/health")
        
        passed = response.status_code == 200
        print_result("Health Endpoint (GET /health)", passed, response)
        
        return passed
    except Exception as e:
        print_result("Health Endpoint (GET /health)", False)
        print(f"Error: {e}")
        return False

# 3. TEST AUTHENTICATION ENDPOINTS
def test_guest_login():
    """Test POST /auth/guest - Guest login (no credentials needed)"""
    try:
        response = requests.post(f"{BASE_URL}/auth/guest")
        
        data = response.json()
        has_token = "token" in data or "access_token" in data
        
        passed = response.status_code == 200 and has_token
        print_result("Guest Login (POST /auth/guest)", passed, response)
        
        # Store token for later use
        return data.get("token") or data.get("access_token")
    except Exception as e:
        print_result("Guest Login (POST /auth/guest)", False)
        print(f"Error: {e}")
        return None

def test_user_login(username="testuser", password="testpass123"):
    """Test POST /auth/login - User login with credentials"""
    try:
        payload = {
            "username": username,
            "password": password
        }
        
        response = requests.post(f"{BASE_URL}/auth/login", json=payload)
        
        data = response.json()
        has_token = "token" in data or "access_token" in data
        
        passed = response.status_code == 200 and has_token
        print_result("User Login (POST /auth/login)", passed, response)
        
        return data.get("token") or data.get("access_token")
    except Exception as e:
        print_result("User Login (POST /auth/login)", False)
        print(f"Error: {e}")
        return None

def test_user_login_invalid():
    """Test POST /auth/login - Invalid credentials"""
    try:
        payload = {
            "username": "invaliduser",
            "password": "wrongpass"
        }
        
        response = requests.post(f"{BASE_URL}/auth/login", json=payload)
        
        # Should fail with 401 or 400
        passed = response.status_code in [400, 401, 422]
        print_result("User Login - Invalid Credentials (POST /auth/login)", passed, response)
        
        return passed
    except Exception as e:
        print_result("User Login - Invalid Credentials (POST /auth/login)", False)
        print(f"Error: {e}")
        return False

def test_logout(token):
    """Test GET /auth/logout - Logout with token"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{BASE_URL}/auth/logout", headers=headers)
        
        passed = response.status_code == 200
        print_result("Logout (GET /auth/logout)", passed, response)
        
        return passed
    except Exception as e:
        print_result("Logout (GET /auth/logout)", False)
        print(f"Error: {e}")
        return False

# 4. TEST ANALYZE SECTOR ENDPOINT
def test_analyze_sector(token, sector="pharmaceuticals"):
    """Test GET /analyze/{sector} - Analyze market opportunity"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{BASE_URL}/analyze/{sector}", headers=headers)
        
        data = response.json()
        
        # Check if response has expected fields
        expected_keys = ["sector", "analysis", "opportunities", "risks"]
        has_expected_keys = all(key in data for key in expected_keys)
        
        passed = response.status_code == 200 and has_expected_keys
        print_result(f"Analyze Sector (GET /analyze/{sector})", passed, response)
        
        return passed
    except Exception as e:
        print_result(f"Analyze Sector (GET /analyze/{sector})", False)
        print(f"Error: {e}")
        return False

def test_analyze_invalid_sector(token):
    """Test GET /analyze/{sector} - Invalid sector"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{BASE_URL}/analyze/invalidsector", headers=headers)
        
        # Should fail with 400 or 404
        passed = response.status_code in [400, 404]
        print_result("Analyze Sector - Invalid Sector (GET /analyze/invalidsector)", passed, response)
        
        return passed
    except Exception as e:
        print_result("Analyze Sector - Invalid Sector (GET /analyze/invalidsector)", False)
        print(f"Error: {e}")
        return False

def test_analyze_without_auth():
    """Test GET /analyze/{sector} - Without authentication"""
    try:
        response = requests.get(f"{BASE_URL}/analyze/pharmaceuticals")
        
        # Should fail with 401 (Unauthorized)
        passed = response.status_code == 401
        print_result("Analyze Sector - Without Auth (GET /analyze/pharmaceuticals)", passed, response)
        
        return passed
    except Exception as e:
        print_result("Analyze Sector - Without Auth (GET /analyze/pharmaceuticals)", False)
        print(f"Error: {e}")
        return False

# 5. TEST RATE LIMITING
def test_rate_limiting(token):
    """Test rate limiting - Should limit to 10 requests/min"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        
        print(f"\n{BLUE}[TEST]{RESET} Rate Limiting Test (10 requests/min limit)")
        print("Sending 12 requests...")
        
        rate_limit_hit = False
        for i in range(12):
            response = requests.get(f"{BASE_URL}/health", headers=headers)
            
            if response.status_code == 429:  # Too Many Requests
                rate_limit_hit = True
                print(f"Request {i+1}: {RED}Rate limited (429){RESET}")
                break
            else:
                print(f"Request {i+1}: {GREEN}OK ({response.status_code}){RESET}")
        
        print_result("Rate Limiting", rate_limit_hit) 
        return rate_limit_hit
    except Exception as e:
        print_result("Rate Limiting", False)
        print(f"Error: {e}")
        return False


# 6. TEST ALL SECTORS
def test_all_sectors(token):
    """Test analyzing all available sectors"""
    sectors = ["pharmaceuticals", "technology", "agriculture"]
    
    results = {}
    for sector in sectors:
        try:
            headers = {"Authorization": f"Bearer {token}"}
            response = requests.get(f"{BASE_URL}/analyze/{sector}", headers=headers)
            
            passed = response.status_code == 200
            results[sector] = passed
            print_result(f"Analyze Sector - {sector.capitalize()}", passed, response)
        except Exception as e:
            results[sector] = False
            print_result(f"Analyze Sector - {sector.capitalize()}", False)
            print(f"Error: {e}")
    
    return results

# MAIN TEST EXECUTION
def run_all_tests():
    """Run all tests in sequence"""
    
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{BLUE}Trade Opportunities API - Test Suite{RESET}")
    print(f"{BLUE}{'='*60}{RESET}")
    print(f"Base URL: {BASE_URL}")
    print(f"Test started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    results = {
        "root": False,
        "health": False,
        "guest_login": None,
        "user_login": None,
        "user_login_invalid": False,
        "analyze_sectors": {},
        "analyze_without_auth": False,
        "rate_limiting": False
    }
    
    # 1. Test root endpoint
    results["root"] = test_root_endpoint()
    
    # 2. Test health endpoint
    results["health"] = test_health_endpoint()
    
    # 3. Test guest login
    print(f"\n{YELLOW}--- Authentication Tests ---{RESET}")
    guest_token = test_guest_login()
    results["guest_login"] = guest_token is not None
    
    # 4. Test user login
    user_token = test_user_login()
    results["user_login"] = user_token is not None
    
    # 5. Test invalid login
    results["user_login_invalid"] = test_user_login_invalid()
    
    # Use guest token for remaining tests
    test_token = guest_token or user_token
    
    if test_token:
        # 6. Test analyze sectors
        print(f"\n{YELLOW}--- Sector Analysis Tests ---{RESET}")
        results["analyze_sectors"] = test_all_sectors(test_token)
        
        # 7. Test invalid sector
        test_analyze_invalid_sector(test_token)
        
        # 8. Test without auth
        print(f"\n{YELLOW}--- Authorization Tests ---{RESET}")
        results["analyze_without_auth"] = test_analyze_without_auth()
        
        # 9. Test rate limiting
        print(f"\n{YELLOW}--- Rate Limiting Tests ---{RESET}")
        results["rate_limiting"] = test_rate_limiting(test_token)
        
        # 10. Test logout
        print(f"\n{YELLOW}--- Session Tests ---{RESET}")
        if user_token:
            test_logout(user_token)
    
    # Print summary
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{BLUE}Test Summary{RESET}")
    print(f"{BLUE}{'='*60}{RESET}")
    
    passed_count = sum([
        results["root"],
        results["health"],
        results["guest_login"] is not None,
        results["user_login"] is not None,
        results["user_login_invalid"],
        results["analyze_without_auth"],
        results["rate_limiting"]
    ])
    
    total_tests = 7
    
    print(f"\nTotal Tests: {total_tests}")
    print(f"Passed: {GREEN}{passed_count}{RESET}")
    print(f"Failed: {RED}{total_tests - passed_count}{RESET}")
    print(f"\nHere is the Detailed Results:")
    print(f"  Root Endpoint: {GREEN if results['root'] else RED}{'✓' if results['root'] else '✗'}{RESET}")
    print(f"  Health Endpoint: {GREEN if results['health'] else RED}{'✓' if results['health'] else '✗'}{RESET}")
    print(f"  Guest Login: {GREEN if results['guest_login'] else RED}{'✓' if results['guest_login'] else '✗'}{RESET}")
    print(f"  User Login: {GREEN if results['user_login'] else RED}{'✓' if results['user_login'] else '✗'}{RESET}")
    print(f"  Invalid Login: {GREEN if results['user_login_invalid'] else RED}{'✓' if results['user_login_invalid'] else '✗'}{RESET}")
    print(f"  Analyze Without Auth: {GREEN if results['analyze_without_auth'] else RED}{'✓' if results['analyze_without_auth'] else '✗'}{RESET}")
    print(f"  Rate Limiting: {GREEN if results['rate_limiting'] else RED}{'✓' if results['rate_limiting'] else '✗'}{RESET}")
    
    for sector, passed in results["analyze_sectors"].items():
        print(f"  Analyze {sector.capitalize()}: {GREEN if passed else RED}{'✓' if passed else '✗'}{RESET}")

if __name__ == "__main__":
    run_all_tests()
