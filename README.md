# 🚀 AutoTest-Pro-X

Advanced Website Testing, Performance Analysis & Security Scanning Tool

## ✨ Features

- 🔗 **Link Checker** - Validate all links on your website
- ⏱️ **Performance Testing** - Measure website load times
- 🔐 **Security Scanner** - Check for security vulnerabilities
- 📄 **PDF Reports** - Generate detailed test reports
- 🎨 **Web Dashboard** - Streamlit-based UI

## 🛠️ Installation

### Requirements
- Python 3.11+
- Virtual Environment

### Setup

```bash
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
📍 Usage
CLI Version
bash
python main.py
Streamlit Dashboard
bash
streamlit run app.py
📊 Test Example
Code
URL: https://example.com
Load Time: 0.71s (Excellent)
Working Links: 95
Broken Links: 2
Security Issues: 5
📁 Project Structure
Code
AutoTest-Pro-X/
├── app.py                  # Streamlit web dashboard
├── main.py                 # CLI version
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
│
├── core/
│   └── engine.py           # Main test engine
│
├── modules/
│   ├── link_checker.py    # Link validation
│   ├── performance.py     # Load time testing
│   └── security.py        # Security scanning
│
├── utils/
│   ├── logger.py          # Logging configuration
│   └── report_generator.py # PDF report generation
│
└── tests/
    ├── test_link_checker.py
    ├── test_performance.py
    └── test_security.py
🧪 Running Tests
bash
pytest tests/ -v --cov
🔧 Technologies Used
Python 3.14
Streamlit - Web UI
Requests - HTTP client
BeautifulSoup - HTML parsing
ReportLab - PDF generation
Pytest - Testing
📝 Features Explained
Link Checker
Crawls all links on a website
Validates HTTP status codes
Reports working and broken links
Performance Testing
Measures page load time
Categorizes performance (Excellent/Good/Acceptable/Slow)
Provides performance metrics
Security Scanner
Checks for security headers
Validates HTTPS implementation
Identifies common vulnerabilities
PDF Reports
Comprehensive test results
Working/broken links summary
Security findings
Performance metrics
🚀 Deployment
Streamlit Cloud (Free)
Push to GitHub
Go to https://streamlit.io/cloud
Deploy from your repository
Docker
bash
docker build -t autotest-pro .
docker run -p 8501:8501 autotest-pro
📧 Contact
Author: Aftab-73
GitHub: https://github.com/Aftab-73
Email: your-email@example.com
📄 License
MIT License - feel free to use this project!

🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

🎯 Roadmap
 Database integration (test history)
 User authentication
 REST API
 AI-powered suggestions
 Scheduled testing
 Slack/Email notifications
 Docker support
