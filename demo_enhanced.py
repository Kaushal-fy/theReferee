"""
Enhanced demo showcasing the new dynamic brand/model selection
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.api_client import api_client

def demo_brand_model_selection():
    """Demonstrate the enhanced brand/model selection functionality"""
    print("🏍️  TheReferee - Enhanced Brand/Model Selection Demo")
    print("=" * 60)
    
    # Demo 1: Show available brands and models
    print("\n1. Available Brands and Models")
    print("-" * 40)
    
    # Get the brand models from the cached function (simulated)
    brand_models = {
        'Honda': ['CBR 150', 'CBR 250', 'CBR 600', 'CBR 1000', 'CB 150', 'CB 250', 'CB 650', 'CB 1000', 'CRF 250', 'CRF 450'],
        'Yamaha': ['R15', 'R25', 'R6', 'R1', 'FZ 150', 'FZ 250', 'MT 15', 'MT 25', 'MT 07', 'MT 09', 'YZF 600'],
        'Kawasaki': ['Ninja 250', 'Ninja 300', 'Ninja 400', 'Ninja 650', 'Ninja 1000', 'Z250', 'Z400', 'Z650', 'Z900', 'ZX-10R'],
        'Suzuki': ['GSX-R150', 'GSX-R250', 'GSX-R600', 'GSX-R1000', 'Gixxer 150', 'Gixxer 250', 'GSX-S750', 'V-Strom 650'],
        'Royal Enfield': ['Classic 350', 'Classic 500', 'Bullet 350', 'Bullet 500', 'Himalayan', 'Interceptor 650', 'Continental GT 650'],
        'KTM': ['Duke 200', 'Duke 250', 'Duke 390', 'Duke 790', 'RC 200', 'RC 390', '1290 Super Duke'],
        'Bajaj': ['Pulsar 150', 'Pulsar 200', 'Pulsar 220', 'Pulsar NS200', 'Dominar 250', 'Dominar 400'],
        'TVS': ['Apache 160', 'Apache 200', 'Apache 310', 'NTorq 125', 'Jupiter 125'],
        'Ducati': ['Panigale V2', 'Panigale V4', 'Monster 821', 'Scrambler 800', 'Multistrada 950'],
        'BMW': ['G 310 R', 'G 310 GS', 'S 1000 RR', 'R 1250 GS', 'F 850 GS']
    }
    
    for brand, models in brand_models.items():
        print(f"\n{brand}:")
        print(f"  Available models: {', '.join(models[:5])}{'...' if len(models) > 5 else ''}")
        print(f"  Total models: {len(models)}")
    
    # Demo 2: Test multi-bike comparison
    print("\n\n2. Multi-Bike Comparison Test")
    print("-" * 40)
    
    test_selections = [
        {'brand': 'Honda', 'model': 'CBR 600'},
        {'brand': 'Yamaha', 'model': 'R6'},
        {'brand': 'Kawasaki', 'model': 'Ninja 650'},
        {'brand': 'Suzuki', 'model': 'GSX-R600'}
    ]
    
    print("Testing comparison with 4 bikes:")
    bikes_data = []
    
    for selection in test_selections:
        print(f"\nFetching {selection['brand']} {selection['model']}...")
        bike_data = api_client.get_bike_specs(selection['brand'], selection['model'])
        if bike_data:
            bikes_data.append(bike_data)
            print(f"  ✓ Engine: {bike_data['engine_displacement']} cc")
            print(f"  ✓ Power: {bike_data['max_power']} HP")
        else:
            print(f"  ✗ Failed to fetch data")
    
    print(f"\nSuccessfully fetched data for {len(bikes_data)} out of {len(test_selections)} bikes")
    
    # Demo 3: Show new UI features
    print("\n\n3. New UI Features")
    print("-" * 40)
    
    print("✅ Dynamic model dropdown population based on brand selection")
    print("✅ Support for comparing up to 5 motorcycles simultaneously")
    print("✅ Add/remove bikes dynamically during selection")
    print("✅ Selected bikes preview in sidebar")
    print("✅ Reset selection functionality")
    print("✅ Enhanced validation for multiple bike selections")
    
    print("\n" + "=" * 60)
    print("Enhanced Demo Complete! 🎉")
    print("\nNew Features in the Streamlit App:")
    print("• Select brand → Models auto-populate in dropdown")
    print("• Compare 2-5 motorcycles at once")
    print("• Add/remove bikes dynamically")
    print("• Better user experience with visual feedback")

if __name__ == "__main__":
    demo_brand_model_selection()