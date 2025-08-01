# Magic Secure Toolkit

A Flask-based web application that provides comprehensive security analysis tools powered by API Ninjas.

## Features

🔗 **URL Security Detector** - Analyzes URLs for potential security risks with intelligent pattern recognition
📧 **Email Validator** - Validates emails and detects disposable/risky addresses
🌐 **DNS Lookup** - Retrieves comprehensive DNS records with human-readable explanations
🗺️ **IP Lookup** - Provides geolocation and network information for IP addresses

## Installation

### 1. Prerequisites
- Python 3.11 or higher
- pip (Python package manager)

### 2. Install Dependencies
```bash
pip install flask requests validators gunicorn
```

### 3. Set up API Key
Get your API key from [API Ninjas](https://api-ninjas.com) and set it as an environment variable:

```bash
export API_NINJAS_KEY="your-api-key-here"
```

### 4. Run the Application

**Development:**
```bash
python main.py
```

**Production:**
```bash
gunicorn --bind 0.0.0.0:5000 --reuse-port --reload main:app
```

The application will be available at `http://localhost:5000`

## File Structure

```
magic-secure-toolkit/
├── app.py              # Main Flask application
├── main.py             # Application launcher
├── templates/          # HTML templates
│   ├── base.html       # Base template with navigation
│   ├── index.html      # Homepage
│   ├── url_detector.html
│   ├── dns_lookup.html
│   ├── ip_lookup.html
│   └── email_validator.html
├── static/             # Static assets
│   ├── css/style.css   # Custom styling
│   └── js/main.js      # JavaScript functionality
└── pyproject.toml      # Python dependencies
```

## API Endpoints Used

- **URL Lookup**: `https://api.api-ninjas.com/v1/urllookup`
- **DNS Lookup**: `https://api.api-ninjas.com/v1/dnslookup`  
- **IP Lookup**: `https://api.api-ninjas.com/v1/iplookup`
- **Email Validation**: `https://api.api-ninjas.com/v1/validateemail`

## Security Features

### URL Detector
- Identifies trusted domains (Google, Facebook, etc.)
- Flags suspicious services (file sharing, URL shorteners)
- Detects high-risk TLDs (.tk, .ml, .ga, etc.)
- Provides risk scoring and actionable recommendations

### Email Validator
- MX record validation
- Disposable email detection
- Format verification
- Security risk assessment

### DNS Lookup
- Comprehensive record analysis
- Human-readable explanations for each record type
- Security assessment of domain configuration

### IP Lookup
- Geographic location data
- ISP and network information
- Security context for IP addresses

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please check the API Ninjas documentation at https://api-ninjas.com/api