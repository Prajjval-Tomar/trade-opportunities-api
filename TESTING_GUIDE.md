# Trade Opportunities API - Testing Guide

## Overview
This guide provides comprehensive testing instructions for the Trade Opportunities API.

## Prerequisites
- Python 3.8+
- FastAPI running on `http://127.0.0.1:8000`
- Required packages: `requests`, `pytest`

Install dependencies:
\`\`\`bash
pip install requests pytest
\`\`\`

## Testing Methods

### Method 1: Using Python Test Suite (Recommended)

Run the complete automated test suite:

\`\`\`bash
python tests/test_api.py
\`\`\`

This will execute:
- Root endpoint verification
- Health check
- Guest login
- User login with valid/invalid credentials
- Sector analysis for all 3 sectors
- Authorization checks
- Rate limiting validation
- Logout functionality

Expected output will show:
\`\`\`
[TEST] Root Endpoint (GET /)
Status: ✓ PASSED

[TEST] Health Endpoint (GET /health)
Status: ✓ PASSED

... (more tests)

Test Summary
============
Total Tests: 7
Passed: 7
Failed: 0
\`\`\`

### Method 2: Using cURL

Make individual requests using cURL:

\`\`\`bash
# 1. Root endpoint
curl http://127.0.0.1:8000/

# 2. Health check
curl http://127.0.0.1:8000/health

# 3. Guest login
curl -X POST http://127.0.0.1:8000/auth/guest

# 4. Analyze a sector (requires token from guest login)
curl -H "Authorization: Bearer YOUR_TOKEN" \
  http://127.0.0.1:8000/analyze/pharmaceuticals
\`\`\`

Or use the provided bash script:
\`\`\`bash
bash tests/curl_examples.sh
\`\`\`

### Method 3: Using Postman

1. Import the collection: `tests/postman_collection.json`
2. Set variable: `base_url = http://127.0.0.1:8000`
3. Get a token from "Guest Login" request
4. Set variable: `token = <token_from_response>`
5. Run requests in the collection

### Method 4: Using Thunder Client

Similar to Postman, import the cURL examples or test individually:
- Copy cURL commands from bash script
- Paste into Thunder Client
- Execute and review responses

### Method 5: Interactive API Documentation

Open FastAPI interactive docs:
\`\`\`
http://127.0.0.1:8000/docs
\`\`\`

This provides:
- Interactive endpoint explorer
- "Try it out" feature for each endpoint
- Real-time response viewing
- Parameter validation

## Expected Test Results

### 1. Root Endpoint
**Request:** `GET /`
**Expected Response:** 200 OK
\`\`\`json
{
  "message": "Welcome to Trade Opportunities API",
  "version": "1.0.0",
  "description": "Analyze market data and get trade opportunity insights",
  "endpoints": {
    "docs": "/docs",
    "login": "POST /auth/login",
    "guest_login": "POST /auth/guest",
    "logout": "GET /auth/logout",
    "analyze": "GET /analyze/{sector}",
    "health": "GET /health"
  }
}
\`\`\`

### 2. Health Endpoint
**Request:** `GET /health`
**Expected Response:** 200 OK
\`\`\`json
{
  "status": "healthy",
  "timestamp": "2025-11-12T10:30:00"
}
\`\`\`

### 3. Guest Login
**Request:** `POST /auth/guest`
**Expected Response:** 200 OK
\`\`\`json
{
  "token": "eyJhbGciOiJIUzI1NiIs...",
  "type": "bearer",
  "expires_in": 3600
}
\`\`\`

### 4. User Login
**Request:** `POST /auth/login`
\`\`\`json
{
  "username": "testuser",
  "password": "testpass123"
}
\`\`\`
**Expected Response:** 200 OK (same as guest login)
**Invalid Credentials:** 401 Unauthorized

### 5. Analyze Sector
**Request:** `GET /analyze/pharmaceuticals` (with token)
**Expected Response:** 200 OK
\`\`\`json
{
  "sector": "pharmaceuticals",
  "analysis": "Strong growth potential...",
  "opportunities": [
    "Biotech innovations",
    "Vaccine development",
    "Generic drug market"
  ],
  "risks": [
    "Regulatory changes",
    "Patent expirations"
  ]
}
\`\`\`

### 6. Rate Limiting
**Behavior:** After 10 requests per minute, returns 429 (Too Many Requests)
\`\`\`json
{
  "detail": "Rate limit exceeded. Maximum 10 requests per minute."
}
\`\`\`

### 7. Authorization
**Request without token:** 401 Unauthorized
\`\`\`json
{
  "detail": "Not authenticated"
}
\`\`\`

## Troubleshooting

### Connection Error
\`\`\`
ConnectionError: Connection refused
\`\`\`
**Solution:** Ensure FastAPI is running: `uvicorn main:app --reload`

### Invalid Token
\`\`\`json
{
  "detail": "Invalid authentication credentials"
}
\`\`\`
**Solution:** Get a new token from guest/user login

### Rate Limit Exceeded
\`\`\`json
{
  "detail": "Rate limit exceeded"
}
\`\`\`
**Solution:** Wait 60 seconds before making more requests

### Sector Not Found
\`\`\`json
{
  "detail": "Sector not found"
}
\`\`\`
**Valid sectors:** pharmaceuticals, technology, agriculture

## Test Coverage Checklist

- [ ] Root endpoint returns correct welcome message
- [ ] Health endpoint responds with 200
- [ ] Guest login works without credentials
- [ ] User login works with valid credentials
- [ ] User login fails with invalid credentials
- [ ] Analyze endpoint requires authentication
- [ ] Analyze returns data for valid sectors
- [ ] Analyze rejects invalid sectors
- [ ] Rate limiting enforces 10 req/min limit
- [ ] Logout successfully clears session
- [ ] All responses have correct HTTP status codes
- [ ] Response JSON matches expected schema

## Performance Testing

To test response times:

\`\`\`bash
# Using Apache Bench
ab -n 100 -c 10 http://127.0.0.1:8000/health

# Using wrk
wrk -t4 -c100 -d30s http://127.0.0.1:8000/health
\`\`\`

## Next Steps

1. Run `python tests/test_api.py` to validate all endpoints
2. Review the test output for any failures
3. Use Postman/cURL for manual testing
4. Check `/docs` for interactive documentation
5. Verify all required functionality works as expected
