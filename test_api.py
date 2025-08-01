
import requests

def test_domain_api():
    """Test the domain API with various domains"""
    domains = ['google.com', 'example.com', 'microsoft.com', 'thisisafakedomainthatdoesnotexist123456.com']
    api_key = 'el0pAvr+9JQcz/ReT3+ZjA==lhPZFaDA8IYb0wAd'
    
    for domain in domains:
        api_url = 'https://api.api-ninjas.com/v1/domain?domain={}'.format(domain)
        response = requests.get(api_url, headers={'X-Api-Key': api_key})
        
        print(f"\n--- Testing: {domain} ---")
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == requests.codes.ok:
            print(f"Response: {response.text}")
        else:
            print(f"Error: {response.status_code}, {response.text}")

if __name__ == "__main__":
    test_domain_api()
