# Web Security Toolkit

## Overview

This is a Flask-based web application that provides various security analysis tools powered by API Ninjas. The application offers a suite of security utilities including URL detection, DNS lookup, IP address lookup, and email validation services through a clean, responsive web interface.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Template Engine**: Jinja2 templates with Flask
- **CSS Framework**: Bootstrap 5 for responsive design
- **JavaScript**: Vanilla JavaScript for form handling and UI interactions
- **Icons**: Font Awesome for consistent iconography
- **Styling**: Custom CSS with CSS variables for theming

### Backend Architecture
- **Framework**: Flask (Python web framework)
- **Architecture Pattern**: Simple MVC pattern with route handlers
- **API Integration**: RESTful API calls to API Ninjas service
- **Error Handling**: Centralized error handling with logging
- **Configuration**: Environment-based configuration for secrets

### Request Flow
1. User submits form through web interface
2. Flask route handler validates input
3. API request made to API Ninjas with proper headers
4. Response processed and formatted for display
5. Results rendered through Jinja2 templates

## Key Components

### Core Application (`app.py`)
- Flask application setup and configuration
- Route handlers for each security tool
- Centralized API request function with error handling
- Session management with secret key configuration

### Entry Point (`main.py`)
- Application launcher with development server configuration
- Host and port configuration for deployment

### Template System
- **Base Template**: Consistent navigation and layout structure
- **Tool Templates**: Individual pages for each security tool
- **Home Template**: Landing page with tool overview cards

### Static Assets
- **CSS**: Custom styling with CSS variables and responsive design
- **JavaScript**: Form validation, loading states, and UI enhancements

## Data Flow

1. **User Input**: Forms collect user data (URLs, domains, IPs, emails)
2. **Validation**: Client-side and server-side input validation
3. **API Request**: Authenticated requests to API Ninjas endpoints
4. **Response Processing**: JSON responses parsed and formatted
5. **Result Display**: Data presented through responsive templates

## External Dependencies

### Third-Party APIs
- **API Ninjas**: Primary service provider for security analysis
  - URL detection endpoint
  - DNS lookup endpoint
  - IP geolocation endpoint
  - Email validation endpoint

### Python Libraries
- **Flask**: Web framework
- **requests**: HTTP client for API calls
- **validators**: Input validation utilities

### Frontend Libraries
- **Bootstrap 5**: CSS framework via CDN
- **Font Awesome**: Icon library via CDN

## Deployment Strategy

### Environment Configuration
- **API_NINJAS_KEY**: Required environment variable for API authentication
- **SESSION_SECRET**: Flask session secret (defaults to dev key)

### Server Configuration
- Development server runs on host `0.0.0.0` port `5000`
- Debug mode enabled for development
- Production deployment would require WSGI server (gunicorn/uWSGI)

### Security Considerations
- API keys stored as environment variables
- Request timeouts implemented (10 seconds)
- Input validation on both client and server side
- HTTPS recommended for production (API key transmission)

### Scalability Notes
- Stateless application design allows horizontal scaling
- API rate limits may require caching layer for high traffic
- Session-based flash messages for user feedback
- No database dependency simplifies deployment