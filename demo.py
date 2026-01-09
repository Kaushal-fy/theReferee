"""
Demo script to showcase TheReferee functionality
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.api_client import api_client
from utils.query_parser import query_parser
from utils.comparison import comparator
import pandas as pd

def demo_motorcycle_comparison():
    """Demonstrate the motorcycle comparison functionality"""
    print("🏍️  TheReferee - Motorcycle Comparison Demo")
    print("=" * 60)
    
    # Demo 1: Natural Language Query Processing
    print("\n1. Natural Language Query Processing")
    print("-" * 40)
    
    sample_queries = [
        "Compare Honda CBR 600 vs Yamaha R6 for sport riding",
        "Which bike is better for city commuting, Honda CB 250 or Yamaha FZ 250?",
        "Show me bikes from Honda with engine > 500cc"
    ]
    
    for query in sample_queries:
        print(f"\nQuery: '{query}'")
        parsed = query_parser.parse_query(query)
        print(f"  Bikes found: {parsed['bikes']}")
        print(f"  Brands: {parsed['brands']}")
        print(f"  Use case: {parsed['use_case']}")
        print(f"  Engine range: {parsed['engine_range']}")
    
    # Demo 2: API Data Fetching
    print("\n\n2. API Data Fetching")
    print("-" * 40)
    
    test_bikes = [
        ("Honda", "CBR 600"),
        ("Yamaha", "R6"),
        ("Kawasaki", "Ninja 650")
    ]
    
    bikes_data = []
    for brand, model in test_bikes:
        print(f"\nFetching {brand} {model}...")
        bike_data = api_client.get_bike_specs(brand, model)
        if bike_data:
            bikes_data.append(bike_data)
            print(f"  ✓ Engine: {bike_data['engine_displacement']} cc")
            print(f"  ✓ Power: {bike_data['max_power']} HP")
            print(f"  ✓ Weight: {bike_data['kerb_weight']} kg")
            print(f"  ✓ Mileage: {bike_data['mileage']} kmpl")
        else:
            print(f"  ✗ Failed to fetch data")
    
    # Demo 3: Comparison Analysis
    if len(bikes_data) >= 2:
        print("\n\n3. Comparison Analysis")
        print("-" * 40)
        
        # Create comparison table
        df = comparator.create_comparison_table(bikes_data)
        print(f"\nComparison Table ({len(df)} bikes):")
        print(df.to_string())
        
        # Generate trade-offs
        print(f"\nTrade-off Analysis:")
        trade_offs = comparator.generate_trade_offs(bikes_data, 'sport')
        for i, trade_off in enumerate(trade_offs[:5], 1):
            print(f"  {i}. {trade_off}")
        
        # Get recommendation
        print(f"\nRecommendation:")
        recommendation = comparator.get_recommendation(bikes_data, 'sport')
        print(f"  {recommendation}")
    
    # Demo 4: Brand Search
    print("\n\n4. Brand Search Functionality")
    print("-" * 40)
    
    print("\nSearching Honda bikes with engine 500-700cc...")
    honda_bikes = api_client.search_bikes_by_brand("Honda", 500, 700)
    
    if honda_bikes:
        print(f"Found {len(honda_bikes)} Honda bikes:")
        for bike in honda_bikes:
            print(f"  - {bike['brand']} {bike['model']} ({bike['engine_displacement']} cc)")
    else:
        print("  No bikes found in the specified range")
    
    print("\n" + "=" * 60)
    print("Demo Complete! 🎉")
    print("\nTo run the full Streamlit application:")
    print("  streamlit run app.py")

if __name__ == "__main__":
    demo_motorcycle_comparison()