# API Security Tester

A comprehensive API security testing tool with an interactive Streamlit dashboard for identifying common security vulnerabilities in REST APIs.

## Features

### Security Tests Included

- **SQL Injection Detection** - Tests for SQL injection vulnerabilities using various payloads
- **Cross-Site Scripting (XSS)** - Detects reflected XSS vulnerabilities
- **Authentication Bypass** - Checks if endpoints are accessible without proper authentication
- **Rate Limiting** - Verifies if rate limiting is implemented
- **CORS Misconfiguration** - Tests for insecure CORS policies
- **Sensitive Data Exposure** - Scans responses for potentially sensitive information

### Dashboard Features

- Real-time security assessment
- Visual vulnerability distribution charts
- Security score calculation (0-100%)
- Hackability assessment
- Detailed test results with severity levels
- Custom header support for authenticated endpoints

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd api-security-tester-main
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Start the Streamlit application:
```bash
streamlit run app.py
```

2. Open your browser and navigate to the provided local URL (typically `http://localhost:8501`)

3. Configure your test parameters:
   - Enter the API base URL (e.g., `https://api.example.com`)
   - Specify the endpoint path (e.g., `/api/users`)
   - Add custom headers if needed (optional)

4. Click "Run Security Tests" to start the assessment

5. Review the results:
   - Security score and metrics
   - Vulnerability distribution chart
   - Detailed findings for each test

## Important Notice

⚠️ **Authorization Required**: Only test APIs that you own or have explicit permission to test. Unauthorized security testing may be illegal and unethical.

This tool is intended for:
- Testing your own APIs
- Authorized penetration testing engagements
- Educational purposes
- Security research with proper authorization

## Dependencies

- `streamlit` - Web application framework
- `plotly` - Interactive visualization library
- `requests` - HTTP library for API testing

## Security Severity Levels

- **Critical** - Immediate action required (e.g., SQL injection, authentication bypass)
- **High** - Should be addressed soon (e.g., XSS vulnerabilities)
- **Medium** - Should be improved (e.g., CORS misconfig, missing rate limiting)
- **None** - No issues detected

## Project Structure

```
api-security-tester-main/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md          # Project documentation
```

## How It Works

The tool performs automated security testing by:

1. Sending crafted payloads to test for common vulnerabilities
2. Analyzing API responses for security weaknesses
3. Calculating a security score based on test results
4. Presenting findings in an easy-to-understand dashboard

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

This project is provided as-is for educational and authorized security testing purposes.

## Disclaimer

This tool is for educational and authorized testing purposes only. The developers are not responsible for any misuse or damage caused by this tool. Always obtain proper authorization before testing any API or system you do not own.
