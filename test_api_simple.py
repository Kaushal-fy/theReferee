"""
Simple test script without Streamlit dependencies
"""
import requests
from urllib.parse import quote

def test_direct_api():
    """Test the API directly"""
    print("Testing direct API call...")
    
    try:
        url = "https://www.bikespecs.org/api/v1/bikes/Honda/CBR%20600"
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        
        data = response.json()
        
        if data.get('success') and data.get('data'):
            bike_data = data['data']
            print(f"✓ Successfully fetched: {bike_data['brand']} {bike_data['model']}")
            
            specs = bike_data.get('specs', {})
            displacement = specs.get('Engine and transmission - Displacement', 'N/A')
            power = specs.get('Engine and transmission - Power', 'N/A')
            weight = specs.get('Weight and dimentions - Wet weight', 'N/A')
            
            print(f"  Engine: {displacement}")
            print(f"  Power: {power}")
            print(f"  Weight: {weight}")
            
            return True
        else:
            print("✗ No data in response")
            return False
            
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

if __name__ == "__main__":
    test_direct_api()