"""
Test script to verify API integration
"""
from utils.api_client import api_client
from utils.query_parser import query_parser
from utils.comparison import comparator

def test_api_integration():
    """Test the API integration with real data"""
    print("Testing TheReferee API Integration...")
    print("=" * 50)
    
    # Test 1: Single bike fetch
    print("\n1. Testing single bike fetch:")
    bike_data = api_client.get_bike_specs("Honda", "CBR 600")
    if bike_data:
        print(f"✓ Successfully fetched: {bike_data['brand']} {bike_data['model']}")
        print(f"  Engine: {bike_data['engine_displacement']} cc")
        print(f"  Power: {bike_data['max_power']} HP")
        print(f"  Weight: {bike_data['kerb_weight']} kg")
    else:
        print("✗ Failed to fetch bike data")
    
    # Test 2: Query parsing
    print("\n2. Testing query parsing:")
    query = "Compare Honda CBR 600 vs Yamaha R6 for sport riding"
    parsed = query_parser.parse_query(query)
    print(f"Query: {query}")
    print(f"✓ Parsed bikes: {parsed['bikes']}")
    print(f"✓ Use case: {parsed['use_case']}")
    
    # Test 3: Comparison with two bikes
    print("\n3. Testing comparison:")
    bike1 = api_client.get_bike_specs("Honda", "CBR 600")
    bike2 = api_client.get_bike_specs("Yamaha", "R6")
    
    if bike1 and bike2:
        bikes_data = [bike1, bike2]
        
        # Create comparison table
        df = comparator.create_comparison_table(bikes_data)
        print(f"✓ Comparison table created with {len(df)} bikes")
        print(f"  Columns: {list(df.columns)}")
        
        # Generate trade-offs
        trade_offs = comparator.generate_trade_offs(bikes_data, 'sport')
        print(f"✓ Generated {len(trade_offs)} trade-offs")
        for i, trade_off in enumerate(trade_offs[:3], 1):
            print(f"  {i}. {trade_off}")
        
        # Get recommendation
        recommendation = comparator.get_recommendation(bikes_data, 'sport')
        print(f"✓ Recommendation: {recommendation}")
    else:
        print("✗ Could not fetch both bikes for comparison")
    
    print("\n" + "=" * 50)
    print("API Integration Test Complete!")

if __name__ == "__main__":
    test_api_integration()