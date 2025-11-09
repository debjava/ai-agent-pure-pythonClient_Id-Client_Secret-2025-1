
import base64
import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def get_access_token(client_id, client_secret, token_url):
    # urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    # Encode credentials
    credentials = f"{client_id}:{client_secret}"
    encoded_credentials = base64.b64encode(credentials.encode()).decode()

    # Prepare headers
    headers = {
        "Content-Type": "application/x-www-form-urlencoded",
        "Authorization": f"Basic {encoded_credentials}"
    }

    # Prepare body
    data = {
        "grant_type": "client_credentials"
    }

    # Send POST request
    response = requests.post(token_url, headers=headers, data=data, verify=False)

    # Raise exception if request failed
    response.raise_for_status()

    # Parse JSON response
    response_body = response.json()

    # Extract access token
    access_token = response_body.get("access_token")
    return access_token

def ask_ai(aiAPIUrl: str, bearerToken: str, promptString: str) -> str:
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"{bearerToken}"
    }
    
    data = promptString
    response = requests.post(aiAPIUrl, headers=headers, data=data, verify=False)
    response.raise_for_status()
    response_body = response.json()
    return response_body

