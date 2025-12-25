import requests
import base64

class SpotifyService:
    CLIENT_ID = "1a80ec43ac584d5994e927ee86af3214"
    CLIENT_SECRET = "2aa71f3c26fd42edbf69863a67deb449"

    @staticmethod
    def get_access_token():
        auth_url = "https://accounts.spotify.com/api/token"
        auth_header = base64.b64encode(f"{SpotifyService.CLIENT_ID}:{SpotifyService.CLIENT_SECRET}".encode()).decode()
        
        response = requests.post(
            auth_url,
            data={"grant_type": "client_credentials"},
            headers={"Authorization": f"Basic {auth_header}"}
        )
        return response.json().get("access_token")

    @staticmethod
    def search_spotify(query, search_type="track"):
        token = SpotifyService.get_access_token()
        search_url = f"https://api.spotify.com/v1/search?q={query}&type={search_type}&limit=5"
        headers = {"Authorization": f"Bearer {token}"}
        
        response = requests.get(search_url, headers=headers)
        return response.json()