# Trade Opportunities API
Please try to run/test 3 or more than 3 times

A FastAPI-based backend service that analyzes market data and provides trade opportunity insights for specific sectors in India.

## Features

- **Sector Analysis**: Analyze specific sectors for trade opportunities
- **JWT Authentication**: Secure API endpoints with JWT tokens
- **Guest Access**: Allow guest users with limited rate limits
- **Rate Limiting**: Prevent API abuse with per-user rate limits (10 req/min)
- **Session Management**: Track user sessions and activity
- **AI Integration**: Leverage Google Gemini API for intelligent analysis
- **Markdown Reports**: Generate detailed sector analysis reports
- **Input Validation**: Prevent injection attacks and validate all inputs
- **Logging**: Comprehensive logging for debugging and monitoring

## Please verfy the Project Structure

\`\`\`
trade_opportunities_api/
├── main.py                    # FastAPI app and main routes
├── security.py                # JWT token handling
├── rate_limiter.py            # Rate limiting logic
├── session_manager.py         # Session management
├── ai_analysis.py             # Gemini AI integration
├── data_collection.py         # Market data fetching
├── utils/
│   ├── validators.py          # Input validation functions
│   └── response_builder.py    # Markdown report generation
├── reports/                   # Generated reports directory
├── requirements.txt           # Python dependencies
├── tests/
│   ├── test_api.py            # Tests all endpoints with valid and invalid inputs

└── README.md                  # This file

### Setup Steps

1. **Clone or download the project**
   \`\`\`bash
   cd trade_opportunities_api
   \`\`\`

2. **Create a virtual environment**
   \`\`\`bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   \`\`\`

3. **Install dependencies**
   \`\`\`bash
   pip install -r requirements.txt
   \`\`\`

4. **Set environment variables (optional)**
   \`\`\`bash
   export SECRET_KEY="your-secret-key-here"
   export GEMINI_API_KEY="your-gemini-api-key-here"
   \`\`\`

5. **Run the application**
   \`\`\`bash
   uvicorn main:app --reload
   \`\`\`

The API will be available at `http://localhost:8000`

## API Endpoints

### Authentication

#### 1. Login with Credentials
\`\`\`
POST /auth/login
Parameters:
  - username (str): Your username
  - password (str): Your password

Response:
{
  "access_token": "jwt-token-here",
  "token_type": "bearer",
  "message": "Login successful"
}
\`\`\`

#### 2. Guest Login
\`\`\`
POST /auth/guest

Response:
{
  "access_token": "jwt-token-here",
  "token_type": "bearer",
  "message": "Guest session created (10 requests/min limit)"
}
\`\`\`

#### 3. Logout
\`\`\`
GET /auth/logout
Headers:
  - Authorization: Bearer {token}

Response:
{
  "message": "Logged out successfully"
}
\`\`\`


#### Analyze a Sector
\`\`\`
GET /analyze/{sector}
Headers:
  - Authorization: Bearer {token}

Path Parameters:
  - sector (str): Sector name (e.g., "pharmaceuticals", "technology", "agriculture")

Response:
{
  "sector": "pharmaceuticals",
  "status": "success",
  "report": "# Sector Analysis: Pharmaceuticals\n...",
  "generated_at": "2024-01-20T10:30:00",
  "user": "username",
  "report_file": "reports/pharmaceuticals_20240120_103000.md"
}
\`\`\`

### Utilities

#### Health Check
\`\`\`
GET /health

Response:
{
  "status": "healthy",
  "timestamp": "2024-01-20T10:30:00",
  "service": "Trade Opportunities API"
}
\`\`\`

## Usage Examples

### 1. Get JWT Token
\`\`\`bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=john&password=secret123"
\`\`\`

### 2. Get Guest Token
\`\`\`bash
curl -X POST "http://localhost:8000/auth/guest"
\`\`\`

### 3. Analyze a Sector
\`\`\`bash
curl -X GET "http://localhost:8000/analyze/pharmaceuticals" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
\`\`\`

### 4. Check Health
\`\`\`bash
curl -X GET "http://localhost:8000/health"
\`\`\`

## API Documentation

Once running, visit `http://localhost:8000/docs` for interactive Swagger UI documentation.

## Rate Limiting

- **Authenticated Users**: 10 requests per minute
- **Guest Users**: 10 requests per minute
- **Rate Limit Exceeded**: Returns 429 status code

## Available Sectors

The API supports analysis for these sectors:
- `pharmaceuticals` - Pharma industry analysis
- `technology` - Tech sector insights
- `agriculture` - Agri-sector opportunities

## Input Validation

The API validates all inputs for security:
- Sector names: Only alphanumeric characters, spaces, and hyphens allowed
- No injection attacks or special characters
- Maximum input length enforcement
- Sanitization of user inputs

## Error Handling

The API returns appropriate HTTP status codes:
- `200`: Success
- `400`: Bad request (invalid input)
- `401`: Unauthorized (missing/invalid token)
- `404`: Not found (sector not found)
- `429`: Rate limit exceeded
- `500`: Internal server error

Error responses include descriptive messages:
\`\`\`json
{
  "detail": "Rate limit exceeded. Max 10 requests per minute."
}
\`\`\`

## Authentication Flow

1. User logs in or creates a guest session
2. API returns JWT token
3. Client includes token in Authorization header: `Bearer {token}`
4. API verifies token for each request
5. Token expires after 60 minutes
6. User can logout to end session

## Gemini API Integration

To enable real Gemini API integration:

1. Get API key from Google Cloud Console
2. Install Google generativeai package: `pip install google-generativeai`
3. Set environment variable: `GEMINI_API_KEY=your-key`
4. Update `ai_analysis.py` to use actual Gemini API

Current implementation uses mock data for demonstration.

## Session Management

- Sessions are stored in memory
- Each user can have one active session
- Sessions expire after 60 minutes of inactivity
- Logout ends the session immediately

## Logging

The application logs:
- Login/logout events
- API requests and responses
- Errors and exceptions
- Rate limit violations
- Session management events

View logs in console output during development.

## Security Features

1. **JWT Authentication**: Secure token-based authentication
2. **Input Validation**: Prevent SQL injection and XSS attacks
3. **Rate Limiting**: Prevent DDoS attacks
4. **CORS**: Configured for safe cross-origin requests
5. **Session Management**: Track and manage user sessions
6. **Error Handling**: Graceful error responses without exposing internals
7. **Logging**: Audit trail for security monitoring

## Performance Considerations

- In-memory storage for sessions and rate limiting
- Asynchronous request handling with FastAPI
- Simulated delays for API calls (production would have real network calls)
- Efficient data structures for rate limiting (deques)

## Future Enhancements

1. Database integration (PostgreSQL, MongoDB)
2. Real Gemini API integration with proper error handling
3. More sectors and market data sources
4. Advanced caching mechanisms
5. WebSocket support for real-time updates
6. User profiles and preferences
7. Report scheduling and email delivery
8. Analytics dashboard

## Troubleshooting

### Port Already in Use
\`\`\`bash
# Use a different port
uvicorn main:app --reload --port 8001
\`\`\`

### Module Not Found Error
\`\`\`bash
# Ensure virtual environment is activated
# Reinstall dependencies
pip install -r requirements.txt
\`\`\`

### Token Expired Error
\`\`\`bash
# Get a new token by logging in again
\`\`\`

## Development Notes

- All user data is stored in memory and lost on application restart
- Mock market data is provided for demonstration
- Logging level is set to INFO
- CORS is allowed from all origins (restrict in production)

## Production Deployment

Before deploying to production:

1. Change `SECRET_KEY` to a strong random value
2. Set up a real database
3. Integrate with actual Gemini API
4. Enable HTTPS
5. Restrict CORS to specific domains
6. Set up proper logging to files
7. Use a production ASGI server (Gunicorn, etc.)
8. Implement request/response rate limiting at proxy level
9. Add monitoring and alerting
10. Set up backup and recovery procedures

## License

MIT License - Feel free to use and modify for your needs.

## Support

For issues or questions, please refer to the code comments and documentation within each module.

---

**API Version:** 1.0.0  
**Last Updated:** 2024-01-20
