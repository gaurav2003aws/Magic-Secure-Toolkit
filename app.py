import os
import logging
import requests
import validators
from flask import Flask, render_template, request, flash, redirect, url_for
from urllib.parse import urlparse
import re

# Configure logging
logging.basicConfig(level=logging.DEBUG)

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key")

# API Ninjas configuration
API_KEY = os.environ.get("API_NINJAS_KEY", "el0pAvr+9JQcz/ReT3+ZjA==lhPZFaDA8IYb0wAd")
API_BASE_URL = "https://api.api-ninjas.com/v1"

# Log API key status on startup
if API_KEY:
    logging.info(f"API Key configured: {API_KEY[:10]}...")
else:
    logging.warning("No API key configured!")

def make_api_request(endpoint, params):
    """Make a request to API Ninjas with proper error handling"""
    headers = {
        'X-Api-Key': API_KEY
    }
    
    try:
        logging.debug(f"Making API request to {endpoint} with params: {params}")
        response = requests.get(f"{API_BASE_URL}/{endpoint}", 
                              headers=headers, 
                              params=params, 
                              timeout=10)
        
        logging.debug(f"API response status: {response.status_code}")
        logging.debug(f"API response content: {response.text}")
        
        response.raise_for_status()
        
        json_response = response.json()
        if not json_response:
            return None, "Empty response from API"
            
        return json_response, None
        
    except requests.exceptions.HTTPError as e:
        if response.status_code == 404:
            return None, "IP address not found in database"
        elif response.status_code == 401:
            return None, "API key authentication failed"
        elif response.status_code == 429:
            return None, "API rate limit exceeded. Please try again later"
        else:
            logging.error(f"HTTP error: {e}")
            return None, f"API returned error: {response.status_code}"
    except requests.exceptions.Timeout:
        logging.error("API request timed out")
        return None, "Request timed out. Please try again"
    except requests.exceptions.RequestException as e:
        logging.error(f"API request failed: {e}")
        return None, "Network error occurred"
    except ValueError as e:
        logging.error(f"JSON decode error: {e}")
        return None, "Invalid response format from API"
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        return None, "An unexpected error occurred"

@app.route('/')
def index():
    """Homepage with navigation to all tools"""
    return render_template('index.html')

@app.route('/about')
def about():
    """About page with detailed tool information"""
    return render_template('about.html')

def analyze_url_security(url, location_data):
    """Analyze URL security based on multiple factors"""
    security_analysis = {
        'risk_level': 'low',
        'risk_score': 0,
        'warnings': [],
        'recommendations': [],
        'is_suspicious': False
    }
    
    parsed_url = urlparse(url)
    domain = parsed_url.netloc.lower() if parsed_url.netloc else parsed_url.path.lower()
    
    # Trusted domains list (major legitimate websites)
    trusted_domains = [
        'google.com', 'facebook.com', 'youtube.com', 'amazon.com', 'microsoft.com',
        'apple.com', 'twitter.com', 'instagram.com', 'linkedin.com', 'wikipedia.org',
        'github.com', 'stackoverflow.com', 'reddit.com', 'netflix.com', 'spotify.com'
    ]
    
    # Known suspicious domains (file sharing, URL shorteners, temporary sites)
    suspicious_domains = [
        'bit.ly', 'tinyurl.com', 'goo.gl', 't.co', 'ow.ly', 'short.link',
        'gifft.me', 'fromsmash.com', 'dropbox.com/s', 'drive.google.com/file',
        'mediafire.com', 'mega.nz', 'anonfiles.com', '4shared.com'
    ]
    
    # High-risk TLDs (commonly used for malicious sites)
    high_risk_tlds = ['.xyz' ,'.tk', '.ml', '.ga', '.cf', '.top', '.click', '.download', 
                      '.zip', '.review', '.country', '.kim', '.work']
    
    # Check if it's a trusted domain
    is_trusted = any(trusted in domain for trusted in trusted_domains)
    if is_trusted:
        security_analysis['risk_level'] = 'low'
        security_analysis['recommendations'].append("This is a well-known legitimate website")
        return security_analysis
    
    # Check for known suspicious domains
    is_suspicious = any(suspicious in domain for suspicious in suspicious_domains)
    if is_suspicious:
        security_analysis['risk_score'] += 60
        security_analysis['warnings'].append("Known file-sharing or URL shortening service")
        security_analysis['recommendations'].append("These services can hide the actual destination")
        security_analysis['is_suspicious'] = True
    
    # Check for high-risk TLDs
    has_risky_tld = any(domain.endswith(tld) for tld in high_risk_tlds)
    if has_risky_tld:
        security_analysis['risk_score'] += 50
        security_analysis['warnings'].append("Uses a domain extension commonly associated with malicious sites")
        security_analysis['is_suspicious'] = True
    
    # Check for suspicious patterns in domain structure
    domain_parts = domain.split('.')
    if len(domain_parts) > 4:  # More than 3 subdomains is unusual
        security_analysis['risk_score'] += 25
        security_analysis['warnings'].append("Unusually complex subdomain structure")
    
    # Check for suspicious character patterns (mixed numbers/letters in strange ways)
    if re.search(r'[0-9]{3,}', domain):  # Long sequences of numbers
        security_analysis['risk_score'] += 20
        security_analysis['warnings'].append("Domain contains unusual number sequences")
    
    # Check for domain length (very short domains can be suspicious)
    main_domain = domain_parts[0] if domain_parts else domain
    if len(main_domain) <= 3 and not is_trusted:
        security_analysis['risk_score'] += 15
        security_analysis['warnings'].append("Very short domain name")
    
    # Check for homograph attacks (domains that look like legitimate ones)
    if any(char in domain for char in ['0', '1', 'l', 'o']) and not is_trusted:
        # This is a basic check - in practice you'd want more sophisticated detection
        security_analysis['risk_score'] += 10
    
    # Set risk level based on score
    if security_analysis['risk_score'] >= 50:
        security_analysis['risk_level'] = 'high'
    elif security_analysis['risk_score'] >= 25:
        security_analysis['risk_level'] = 'medium'
    else:
        security_analysis['risk_level'] = 'low'
    
    # Add recommendations based on risk level
    if security_analysis['risk_level'] == 'high':
        security_analysis['recommendations'].append("⚠️ High risk - Avoid visiting this URL")
        security_analysis['recommendations'].append("🛡️ If you must access, use antivirus protection")
        security_analysis['recommendations'].append("🔍 Verify the source before proceeding")
    elif security_analysis['risk_level'] == 'medium':
        security_analysis['recommendations'].append("⚡ Medium risk - Exercise caution")
        security_analysis['recommendations'].append("✅ Ensure you trust the source")
        security_analysis['recommendations'].append("🔒 Consider using a secure browser")
    else:
        if not security_analysis['recommendations']:  # Only add if no other recommendations
            security_analysis['recommendations'].append("✅ Appears to be a standard domain")
            security_analysis['recommendations'].append("🔍 Always verify unfamiliar links")
    
    return security_analysis

@app.route('/url', methods=['GET', 'POST'])
def url_detector():
    """URL detection tool with enhanced security analysis"""
    result = None
    error = None
    security_analysis = None
    
    if request.method == 'POST':
        url = request.form.get('url', '').strip()
        
        if not url:
            error = "Please enter a URL"
        elif not validators.url(url):
            error = "Please enter a valid URL"
        else:
            # Extract domain from URL for API call
            parsed_url = urlparse(url)
            domain = parsed_url.netloc or parsed_url.path
            
            # Get location data
            result, api_error = make_api_request('urllookup', {'url': domain})
            if api_error:
                error = f"API Error: {api_error}"
            elif not result:
                error = "No data received from API"
            else:
                # Perform security analysis
                security_analysis = analyze_url_security(url, result)
    
    return render_template('url_detector.html', result=result, error=error, security_analysis=security_analysis)

def check_domain_with_dns(domain):
    """Enhanced domain checking using DNS lookups and common sense validation"""
    import socket
    
    # Well-known domains that are definitely registered
    well_known_domains = [
        'google.com', 'facebook.com', 'youtube.com', 'amazon.com', 'microsoft.com',
        'apple.com', 'twitter.com', 'instagram.com', 'linkedin.com', 'wikipedia.org',
        'github.com', 'stackoverflow.com', 'reddit.com', 'netflix.com', 'spotify.com',
        'example.com', 'test.com', 'demo.com'
    ]
    
    domain_lower = domain.lower()
    
    # Check if it's a well-known domain
    if domain_lower in well_known_domains:
        return {
            'domain': domain,
            'available': False,
            'creation_date': 'Unknown (well-known domain)',
            'registrar': 'Unknown',
            'is_available': False,
            'status_message': 'This is a well-known registered domain',
            'status_class': 'warning',
            'check_method': 'Known domain database'
        }
    
    # Try DNS lookup to see if domain resolves
    try:
        socket.gethostbyname(domain)
        # If we can resolve it, it's likely registered
        return {
            'domain': domain,
            'available': False,
            'creation_date': 'Unknown (DNS resolution successful)',
            'registrar': 'Unknown',
            'is_available': False,
            'status_message': 'Domain resolves - likely registered',
            'status_class': 'warning',
            'check_method': 'DNS resolution check'
        }
    except socket.gaierror:
        # Domain doesn't resolve, might be available
        return {
            'domain': domain,
            'available': True,
            'creation_date': None,
            'registrar': None,
            'is_available': True,
            'status_message': 'Domain does not resolve - possibly available',
            'status_class': 'success',
            'check_method': 'DNS resolution check'
        }

@app.route('/dns', methods=['GET', 'POST'])
def dns_lookup():
    """Domain lookup tool using Domain API with enhanced validation"""
    result = None
    error = None
    
    if request.method == 'POST':
        domain = request.form.get('domain', '').strip()
        
        if not domain:
            error = "Please enter a domain name"
        elif not validators.domain(domain):
            error = "Please enter a valid domain name"
        else:
            # First try the API
            api_result, api_error = make_api_request('domain', {'domain': domain})
            
            if api_error:
                # If API fails, fall back to DNS checking
                logging.warning(f"API failed for {domain}: {api_error}")
                result = check_domain_with_dns(domain)
                result['api_note'] = f"API unavailable: {api_error}"
            elif not api_result:
                # If no API result, fall back to DNS checking
                result = check_domain_with_dns(domain)
                result['api_note'] = "No data from API"
            else:
                # Process the API result but validate it
                result = api_result
                
                # Add formatted fields for better display
                if isinstance(result, dict):
                    result['domain'] = result.get('domain', domain)
                    api_available = result.get('available', False)
                    
                    # Cross-check with DNS for well-known domains
                    dns_check = check_domain_with_dns(domain)
                    
                    # If API says google.com is available, override with DNS check
                    if api_available and not dns_check['is_available']:
                        logging.warning(f"API incorrectly reports {domain} as available, using DNS check")
                        result = dns_check
                        result['api_note'] = "API result corrected using DNS validation"
                    else:
                        result['is_available'] = api_available
                        result['creation_date'] = result.get('creation_date')
                        result['registrar'] = result.get('registrar')
                        result['check_method'] = 'API Ninjas Domain API'
                        
                        # Add status message
                        if result['is_available']:
                            result['status_message'] = "This domain appears to be available for registration"
                            result['status_class'] = "success"
                        else:
                            result['status_message'] = "This domain is already registered"
                            result['status_class'] = "warning"
    
    return render_template('dns_lookup.html', result=result, error=error)

@app.route('/ip', methods=['GET', 'POST'])
def ip_lookup():
    """IP lookup tool"""
    result = None
    error = None
    
    if request.method == 'POST':
        ip_address = request.form.get('ip_address', '').strip()
        
        if not ip_address:
            error = "Please enter an IP address"
        elif not (validators.ipv4(ip_address) or validators.ipv6(ip_address)):
            error = "Please enter a valid IP address"
        else:
            api_result, api_error = make_api_request('iplookup', {'address': ip_address})
            if api_error:
                error = f"API Error: {api_error}"
            elif not api_result:
                error = "No information found for this IP address"
            else:
                # Process the API result and add validation status
                result = api_result
                
                # Handle premium-only fields - replace with None if they contain premium message
                premium_message = "Available for premium subscribers only."
                for field in ['city', 'zip', 'lat', 'lon', 'isp']:
                    if result.get(field) == premium_message:
                        result[field] = None
                
                # Convert lat/lon to float if they are valid numbers
                for coord in ['lat', 'lon']:
                    if result.get(coord) is not None:
                        try:
                            result[coord] = float(result[coord])
                        except (ValueError, TypeError):
                            result[coord] = None
                
                # Add is_valid field based on whether we got meaningful data
                result['is_valid'] = bool(
                    result.get('country') or 
                    result.get('city') or 
                    result.get('region') or 
                    result.get('isp')
                )
                # Ensure address field is set
                if not result.get('address'):
                    result['address'] = ip_address
    
    return render_template('ip_lookup.html', result=result, error=error)

@app.route('/email', methods=['GET', 'POST'])
def email_validator():
    """Email validation tool"""
    result = None
    error = None
    
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        
        if not email:
            error = "Please enter an email address"
        elif not validators.email(email):
            error = "Please enter a valid email address"
        else:
            result, api_error = make_api_request('validateemail', {'email': email})
            if api_error:
                error = f"API Error: {api_error}"
            elif not result:
                error = "Unable to validate this email address"
    
    return render_template('email_validator.html', result=result, error=error)

@app.route('/api-test')
def api_test():
    """Test API connectivity and key validation"""
    if not API_KEY:
        return {"error": "No API key configured"}, 400
    
    # Test with a simple domain lookup
    test_result, test_error = make_api_request('domain', {'domain': 'google.com'})
    
    return {
        "api_key_present": bool(API_KEY),
        "api_key_preview": API_KEY[:10] + "..." if API_KEY else None,
        "test_result": test_result,
        "test_error": test_error,
        "api_base_url": API_BASE_URL
    }

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
