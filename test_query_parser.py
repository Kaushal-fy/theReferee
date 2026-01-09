"""
Test script to verify query parsing functionality
"""
from utils.query_parser import query_parser
from utils.api_client import api_client

def test_query_parsing():
    """Test various query patterns"""
    print("🔍 Testing Query Parser")
    print("=" * 50)
    
    test_queries = [
        "Compare KTM Duke 250 vs Yamaha R15 for city commuting",
        "Honda CBR 600 vs Yamaha R6 for sport riding",
        "Which is better Kawasaki Ninja 650 or Suzuki GSX-R600?",
        "Compare Royal Enfield Classic 350 vs Bajaj Dominar 400",
        "KTM RC 390 vs Honda CBR 250 for track riding",
        "Ducati Panigale V2 vs BMW S 1000 RR comparison"
    ]
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n{i}. Query: '{query}'")
        parsed = query_parser.parse_query(query)
        
        print(f"   Bikes found: {len(parsed['bikes'])}")
        for bike in parsed['bikes']:
            print(f"     - {bike['brand']} {bike['model']}")
        
        print(f"   Brands: {parsed['brands']}")
        print(f"   Use case: {parsed['use_case']}")
        
        # Test API calls for the first query
        if i == 1:
            print(f"\n   Testing API calls for first query:")
            for bike in parsed['bikes']:
                print(f"     Fetching {bike['brand']} {bike['model']}...")
                bike_data = api_client.get_bike_specs(bike['brand'], bike['model'])
                if bike_data:
                    print(f"       ✓ Success: {bike_data['engine_displacement']} cc, {bike_data['max_power']} HP")
                else:
                    print(f"       ✗ Failed to fetch data")

def test_specific_issue():
    """Test the specific issue reported"""
    print("\n" + "=" * 50)
    print("🐛 Testing Specific Issue: 'Compare KTM Duke 250 vs Yamaha R15 for city commuting'")
    print("=" * 50)
    
    query = "Compare KTM Duke 250 vs Yamaha R15 for city commuting"
    parsed = query_parser.parse_query(query)
    
    print(f"Query: {query}")
    print(f"Parsed result: {parsed}")
    
    if len(parsed['bikes']) >= 2:
        print("✅ SUCCESS: Found 2 or more bikes for comparison")
        
        # Test API fetching
        bikes_data = []
        for bike in parsed['bikes']:
            print(f"\nFetching {bike['brand']} {bike['model']}...")
            bike_data = api_client.get_bike_specs(bike['brand'], bike['model'])
            if bike_data:
                bikes_data.append(bike_data)
                print(f"  ✓ Engine: {bike_data['engine_displacement']} cc")
                print(f"  ✓ Power: {bike_data['max_power']} HP")
                print(f"  ✓ Weight: {bike_data['kerb_weight']} kg")
            else:
                print(f"  ✗ Failed to fetch data")
        
        print(f"\nResult: Successfully fetched {len(bikes_data)} out of {len(parsed['bikes'])} bikes")
        
        if len(bikes_data) >= 2:
            print("✅ READY FOR COMPARISON: Multiple bikes with data available")
        else:
            print("❌ ISSUE: Not enough bikes with valid data for comparison")
            
    else:
        print("❌ ISSUE: Parser only found", len(parsed['bikes']), "bike(s)")
        print("Expected: 2 bikes (KTM Duke 250 and Yamaha R15)")

if __name__ == "__main__":
    test_query_parsing()
    test_specific_issue()