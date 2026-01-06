import requests

# Configuration
BASE_URL = "http://localhost:8000"  # Change if your API is hosted elsewhere
TEST_IMAGE_PATH = "medicine.jpg"  # Path to your test image

def test_medicine_analysis():
    """Test the medicine analysis endpoint with medicine.jpeg"""
    print(f"\nTesting /analyze-medicine/ endpoint with {TEST_IMAGE_PATH}...")
    
    try:
        # Check if test image exists
        with open(TEST_IMAGE_PATH, 'rb') as f:
            files = {'file': (TEST_IMAGE_PATH, f, 'image/jpeg')}
            
            # Make the API request
            response = requests.post(
                f"{BASE_URL}/analyze-medicine/",
                files=files
            )
            
            # Print response details
            print(f"Status Code: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                print("\n✅ Analysis Successful!")
                print(f"Status: {result['status']}")
                print("\nAnalysis Content:")
                print("=" * 50)
                print(result['analysis'])
                print("=" * 50)
            else:
                print("\n❌ Analysis Failed!")
                print(f"Error: {response.text}")

    except FileNotFoundError:
        print(f"\n❌ Error: Test image not found at '{TEST_IMAGE_PATH}'")
        print("Please make sure 'medicine.jpeg' exists in the same directory as this script")
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")

if __name__ == "__main__":
    print("Starting Medicine Analysis API Test...")
    test_medicine_analysis()