import requests

# Configuration
API_URL = "http://localhost:8000/search-medical-videos/"
MEDICAL_QUERY = "headache relief"  # Change this to test different symptoms

def test_video_search(query):
    """Simple test for the medical video search endpoint"""
    try:
        print(f"🔍 Searching YouTube for medical videos about: '{query}'")
        
        # Make the API request
        response = requests.post(API_URL, params={"query": query})
        response.raise_for_status()  # Raise error for bad status codes
        
        # Process the response
        result = response.json()
        
        if result["status"] == "success":
            print("✅ Found these medical videos:")
            for i, video_url in enumerate(result["videos"], 1):
                print(f"{i}. {video_url}")
        else:
            print(f"❌ Error: {result.get('error', 'Unknown error')}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to connect to API: {str(e)}")

if __name__ == "__main__":
    test_video_search(MEDICAL_QUERY)