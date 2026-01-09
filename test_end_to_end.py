"""
End-to-end test to simulate the full comparison workflow
"""
from utils.query_parser import query_parser
from utils.api_client import api_client
from utils.comparison import comparator

def test_full_comparison_workflow():
    """Test the complete comparison workflow"""
    print("🏍️ End-to-End Comparison Test")
    print("=" * 60)
    
    # Test the specific failing query
    query = "Compare KTM Duke 250 vs Yamaha R15 for city commuting"
    print(f"Query: {query}")
    print("-" * 60)
    
    # Step 1: Parse query
    print("Step 1: Parsing query...")
    parsed_query = query_parser.parse_query(query)
    print(f"✓ Found {len(parsed_query['bikes'])} bikes:")
    for bike in parsed_query['bikes']:
        print(f"  - {bike['brand']} {bike['model']}")
    print(f"✓ Use case: {parsed_query['use_case']}")
    
    # Step 2: Fetch bike data
    print(f"\nStep 2: Fetching bike data...")
    bikes_data = []
    
    for bike in parsed_query['bikes']:
        print(f"  Fetching {bike['brand']} {bike['model']}...")
        bike_data = api_client.get_bike_specs(bike['brand'], bike['model'])
        if bike_data:
            bikes_data.append(bike_data)
            print(f"    ✓ Success: {bike_data['engine_displacement']} cc, {bike_data['max_power']} HP")
        else:
            print(f"    ✗ Failed to fetch data")
    
    print(f"✓ Successfully fetched {len(bikes_data)} out of {len(parsed_query['bikes'])} bikes")
    
    # Step 3: Create comparison
    if len(bikes_data) >= 2:
        print(f"\nStep 3: Creating comparison...")
        
        # Create comparison table
        df = comparator.create_comparison_table(bikes_data)
        print(f"✓ Comparison table created with {len(df)} bikes")
        print(f"  Specifications: {list(df.columns)}")
        
        # Generate trade-offs
        trade_offs = comparator.generate_trade_offs(bikes_data, parsed_query['use_case'])
        print(f"✓ Generated {len(trade_offs)} trade-offs:")
        for i, trade_off in enumerate(trade_offs[:3], 1):
            print(f"  {i}. {trade_off}")
        
        # Get recommendation
        recommendation = comparator.get_recommendation(bikes_data, parsed_query['use_case'])
        print(f"✓ Recommendation: {recommendation}")
        
        print(f"\n🎉 SUCCESS: Full comparison workflow completed!")
        
        # Display comparison table
        print(f"\nComparison Table:")
        print(df.to_string())
        
    else:
        print(f"\n❌ FAILED: Not enough bikes with data for comparison")

def test_multiple_queries():
    """Test multiple sample queries"""
    print("\n" + "=" * 60)
    print("🧪 Testing Multiple Sample Queries")
    print("=" * 60)
    
    sample_queries = [
        "Compare KTM Duke 250 vs Yamaha R15 for city commuting",
        "Honda CBR 600 vs Yamaha R6 for sport riding", 
        "Which is better for touring, Royal Enfield Himalayan or KTM Duke 390?",
        "Compare Bajaj Pulsar 220 vs TVS Apache 200 for daily use",
        "Kawasaki Ninja 300 vs Honda CBR 250 comparison"
    ]
    
    for i, query in enumerate(sample_queries, 1):
        print(f"\n{i}. Testing: '{query}'")
        
        # Parse query
        parsed = query_parser.parse_query(query)
        bikes_found = len(parsed['bikes'])
        
        if bikes_found >= 2:
            print(f"   ✅ Parser: Found {bikes_found} bikes")
            
            # Test API fetch for first bike only (to save time)
            first_bike = parsed['bikes'][0]
            bike_data = api_client.get_bike_specs(first_bike['brand'], first_bike['model'])
            if bike_data:
                print(f"   ✅ API: {first_bike['brand']} {first_bike['model']} data available")
            else:
                print(f"   ⚠️  API: {first_bike['brand']} {first_bike['model']} data not available")
        else:
            print(f"   ❌ Parser: Only found {bikes_found} bike(s)")
    
    print(f"\n🏁 Sample Queries Test Complete!")

if __name__ == "__main__":
    test_full_comparison_workflow()
    test_multiple_queries()