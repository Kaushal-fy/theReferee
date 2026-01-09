"""
TheReferee - Motorcycle Comparison Application
A Streamlit app for comparing motorcycles using natural language queries
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import io

# Import utility modules
from utils.api_client import api_client
from utils.query_parser import query_parser
from utils.comparison import comparator


@st.cache_data
def get_brand_models():
    """
    Get available models for each brand
    Returns a dictionary with brand names as keys and model lists as values
    """
    return {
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


def main():
    st.set_page_config(
        page_title="TheReferee - Motorcycle Comparison",
        page_icon="🏍️",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.title("🏍️ TheReferee - Motorcycle Comparison")
    st.markdown("Compare motorcycles using natural language queries")
    
    # Initialize session state
    if 'comparison_history' not in st.session_state:
        st.session_state.comparison_history = []
    if 'current_bikes' not in st.session_state:
        st.session_state.current_bikes = []
    
    # Sidebar
    with st.sidebar:
        st.header("Query Input")
        
        # Natural language query input
        query = st.text_area(
            "Enter your comparison query:",
            placeholder="e.g., Compare Honda CBR 150 vs Yamaha R15 for city commuting",
            height=100
        )
        
        # Manual selection option
        st.subheader("Or Select Manually")
        
        # Get available models for each brand
        brand_models = get_brand_models()
        
        # Dynamic bike selection
        if 'selected_bikes' not in st.session_state:
            st.session_state.selected_bikes = [{'brand': '', 'model': ''}, {'brand': '', 'model': ''}]
        
        # Display current bike selections
        for i, bike_selection in enumerate(st.session_state.selected_bikes):
            col1, col2, col3 = st.columns([3, 3, 1])
            
            with col1:
                brand = st.selectbox(
                    f"Brand {i+1}", 
                    [""] + list(brand_models.keys()), 
                    key=f"brand_{i}",
                    index=0 if not bike_selection['brand'] else list(brand_models.keys()).index(bike_selection['brand']) + 1 if bike_selection['brand'] in brand_models else 0
                )
                st.session_state.selected_bikes[i]['brand'] = brand
            
            with col2:
                available_models = brand_models.get(brand, []) if brand else []
                model = st.selectbox(
                    f"Model {i+1}", 
                    [""] + available_models, 
                    key=f"model_{i}",
                    index=0 if not bike_selection['model'] else available_models.index(bike_selection['model']) + 1 if bike_selection['model'] in available_models else 0
                )
                st.session_state.selected_bikes[i]['model'] = model
            
            with col3:
                if len(st.session_state.selected_bikes) > 2 and st.button("🗑️", key=f"remove_{i}", help="Remove this bike"):
                    st.session_state.selected_bikes.pop(i)
                    st.rerun()
        
        # Add more bikes button
        col1, col2 = st.columns([1, 1])
        with col1:
            if st.button("➕ Add Another Bike") and len(st.session_state.selected_bikes) < 5:
                st.session_state.selected_bikes.append({'brand': '', 'model': ''})
                st.rerun()
        
        with col2:
            if st.button("🔄 Reset Selection"):
                st.session_state.selected_bikes = [{'brand': '', 'model': ''}, {'brand': '', 'model': ''}]
                st.rerun()
        
        # Show selected bikes summary
        valid_selections = [bike for bike in st.session_state.selected_bikes if bike['brand'] and bike['model']]
        if valid_selections:
            st.subheader("Selected Bikes")
            for i, bike in enumerate(valid_selections, 1):
                st.write(f"{i}. **{bike['brand']} {bike['model']}**")
        
        # Action buttons
        if st.button("🔍 Compare", type="primary"):
            if query.strip():
                process_natural_language_query(query)
            else:
                # Check manual selections
                valid_bikes = []
                for bike in st.session_state.selected_bikes:
                    if bike['brand'] and bike['model']:
                        valid_bikes.append(bike)
                
                if len(valid_bikes) >= 2:
                    process_manual_selection_multiple(valid_bikes)
                elif len(valid_bikes) == 1:
                    st.warning("Please select at least 2 bikes for comparison")
                else:
                    st.error("Please enter a query or select at least 2 bikes manually")
        
        if st.button("🗑️ Clear Results"):
            st.session_state.current_bikes = []
            st.rerun()
        
        # Comparison history
        if st.session_state.comparison_history:
            st.subheader("Recent Comparisons")
            for i, comparison in enumerate(st.session_state.comparison_history[-5:]):
                if st.button(f"📋 {comparison}", key=f"history_{i}"):
                    process_natural_language_query(comparison)
    
    # Main content area
    if st.session_state.current_bikes:
        display_comparison_results()
    else:
        display_welcome_screen()


def process_natural_language_query(query: str):
    """Process natural language query and fetch bike data"""
    with st.spinner("Processing your query..."):
        # Parse the query
        parsed_query = query_parser.parse_query(query)
        
        bikes_data = []
        
        # Fetch data for specific bikes mentioned in query
        for bike in parsed_query['bikes']:
            bike_data = api_client.get_bike_specs(bike['brand'], bike['model'])
            if bike_data:
                bikes_data.append(bike_data)
        
        # If no specific bikes found, search by brands and engine range
        if not bikes_data and parsed_query['brands']:
            for brand in parsed_query['brands']:
                if parsed_query['engine_range']:
                    min_cc, max_cc = parsed_query['engine_range']
                    brand_bikes = api_client.search_bikes_by_brand(brand, min_cc, max_cc)
                    bikes_data.extend(brand_bikes[:2])  # Limit to 2 bikes per brand
                else:
                    brand_bikes = api_client.search_bikes_by_brand(brand)
                    bikes_data.extend(brand_bikes[:2])  # Limit to 2 bikes per brand
        
        if bikes_data:
            st.session_state.current_bikes = bikes_data
            st.session_state.current_use_case = parsed_query.get('use_case')
            
            # Add to history
            if query not in st.session_state.comparison_history:
                st.session_state.comparison_history.append(query)
            
            st.success(f"Found {len(bikes_data)} motorcycle(s) for comparison")
        else:
            st.error("No motorcycles found for your query. Please try different brands or models.")


def process_manual_selection_multiple(selected_bikes: list):
    """Process multiple manual bike selections"""
    with st.spinner("Fetching motorcycle data..."):
        bikes_data = []
        
        for bike in selected_bikes:
            bike_data = api_client.get_bike_specs(bike['brand'], bike['model'])
            if bike_data:
                bikes_data.append(bike_data)
        
        if bikes_data:
            st.session_state.current_bikes = bikes_data
            st.session_state.current_use_case = None
            st.success(f"Found {len(bikes_data)} motorcycle(s) for comparison")
            
            # Add to history
            bike_names = [f"{bike['brand']} {bike['model']}" for bike in selected_bikes if bike['brand'] and bike['model']]
            comparison_query = f"Compare {' vs '.join(bike_names)}"
            if comparison_query not in st.session_state.comparison_history:
                st.session_state.comparison_history.append(comparison_query)
        else:
            st.error("Could not fetch data for any of the selected motorcycles. Please check the brand and model names.")


def process_manual_selection(brand1: str, model1: str, brand2: str, model2: str):
    """Process manual bike selection"""
    with st.spinner("Fetching motorcycle data..."):
        bikes_data = []
        
        # Fetch first bike
        bike1_data = api_client.get_bike_specs(brand1, model1)
        if bike1_data:
            bikes_data.append(bike1_data)
        
        # Fetch second bike
        bike2_data = api_client.get_bike_specs(brand2, model2)
        if bike2_data:
            bikes_data.append(bike2_data)
        
        if bikes_data:
            st.session_state.current_bikes = bikes_data
            st.session_state.current_use_case = None
            st.success(f"Found {len(bikes_data)} motorcycle(s) for comparison")
        else:
            st.error("Could not fetch data for the selected motorcycles. Please check the brand and model names.")


def display_comparison_results():
    """Display the comparison results"""
    bikes_data = st.session_state.current_bikes
    use_case = getattr(st.session_state, 'current_use_case', None)
    
    # Create comparison table
    df = comparator.create_comparison_table(bikes_data)
    
    if df.empty:
        st.error("No comparison data available")
        return
    
    # Display bikes being compared
    bike_names = [f"{bike.get('brand', 'Unknown')} {bike.get('model', 'Unknown')}" for bike in bikes_data]
    st.subheader(f"Comparing: {' vs '.join(bike_names)}")
    
    # Tabs for different views
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Specifications", "📈 Charts", "⚖️ Trade-offs", "💡 Recommendation"])
    
    with tab1:
        display_specifications_table(df)
    
    with tab2:
        display_charts(df, bikes_data)
    
    with tab3:
        display_trade_offs(bikes_data, use_case)
    
    with tab4:
        display_recommendation(bikes_data, use_case)


def display_specifications_table(df: pd.DataFrame):
    """Display the specifications comparison table"""
    st.subheader("Detailed Specifications")
    
    # Style the dataframe
    styled_df = df.style.apply(highlight_differences, axis=1)
    st.dataframe(styled_df, width='stretch')
    
    # Export functionality
    col1, col2 = st.columns([1, 4])
    with col1:
        if st.button("📥 Export CSV"):
            csv_buffer = io.StringIO()
            df.to_csv(csv_buffer)
            st.download_button(
                label="Download CSV",
                data=csv_buffer.getvalue(),
                file_name="motorcycle_comparison.csv",
                mime="text/csv"
            )


def display_charts(df: pd.DataFrame, bikes_data: list):
    """Display interactive charts"""
    st.subheader("Visual Comparison")
    
    # Numeric columns for charting
    numeric_cols = []
    for col in df.columns:
        try:
            pd.to_numeric(df[col], errors='raise')
            numeric_cols.append(col)
        except:
            continue
    
    if not numeric_cols:
        st.info("No numeric data available for charting")
        return
    
    # Chart type selection
    chart_type = st.selectbox("Select Chart Type", ["Bar Chart", "Radar Chart"])
    
    if chart_type == "Bar Chart":
        display_bar_chart(df, numeric_cols)
    else:
        display_radar_chart(df, numeric_cols)


def display_bar_chart(df: pd.DataFrame, numeric_cols: list):
    """Display bar chart comparison"""
    selected_metrics = st.multiselect(
        "Select metrics to compare:",
        numeric_cols,
        default=numeric_cols[:4] if len(numeric_cols) >= 4 else numeric_cols
    )
    
    if selected_metrics:
        # Create subplots
        fig = make_subplots(
            rows=len(selected_metrics), cols=1,
            subplot_titles=selected_metrics,
            vertical_spacing=0.1
        )
        
        for i, metric in enumerate(selected_metrics):
            fig.add_trace(
                go.Bar(
                    x=df.index,
                    y=pd.to_numeric(df[metric], errors='coerce'),
                    name=metric,
                    showlegend=False
                ),
                row=i+1, col=1
            )
        
        fig.update_layout(height=200*len(selected_metrics), title="Specifications Comparison")
        st.plotly_chart(fig, width='stretch')


def display_radar_chart(df: pd.DataFrame, numeric_cols: list):
    """Display radar chart comparison"""
    if len(df) > 5:
        st.warning("Radar chart works best with 5 or fewer motorcycles")
    
    selected_metrics = st.multiselect(
        "Select metrics for radar chart:",
        numeric_cols,
        default=numeric_cols[:6] if len(numeric_cols) >= 6 else numeric_cols
    )
    
    if selected_metrics and len(selected_metrics) >= 3:
        fig = go.Figure()
        
        for bike in df.index:
            values = []
            for metric in selected_metrics:
                val = pd.to_numeric(df.loc[bike, metric], errors='coerce')
                values.append(val if pd.notna(val) else 0)
            
            fig.add_trace(go.Scatterpolar(
                r=values,
                theta=selected_metrics,
                fill='toself',
                name=bike
            ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(visible=True)
            ),
            showlegend=True,
            title="Radar Chart Comparison"
        )
        
        st.plotly_chart(fig, width='stretch')
    else:
        st.info("Please select at least 3 metrics for radar chart")


def display_trade_offs(bikes_data: list, use_case: str):
    """Display trade-off analysis"""
    st.subheader("Trade-off Analysis")
    
    trade_offs = comparator.generate_trade_offs(bikes_data, use_case)
    
    if trade_offs:
        for i, trade_off in enumerate(trade_offs, 1):
            st.write(f"**{i}.** {trade_off}")
    else:
        st.info("No trade-offs identified for the current comparison")


def display_recommendation(bikes_data: list, use_case: str):
    """Display recommendation"""
    st.subheader("Recommendation")
    
    recommendation = comparator.get_recommendation(bikes_data, use_case)
    st.write(recommendation)
    
    if use_case:
        st.info(f"This recommendation is tailored for **{use_case}** riding")


def display_welcome_screen():
    """Display welcome screen with sample queries"""
    st.markdown("""
    ## Welcome to TheReferee! 🏍️
    
    Compare motorcycles using natural language queries. Here are some examples to get you started:
    
    ### Sample Queries:
    - "Compare Honda CBR 150 vs Yamaha R15 for city commuting"
    - "Which bike is better for long rides, Honda CBR 600 or Enfield Bullet 350?"
    - "Compare bikes from Honda with engine > 150cc"
    - "Show me Yamaha vs Kawasaki sport bikes"
    
    ### How to Use:
    1. **Natural Language**: Type your comparison query in the sidebar
    2. **Manual Selection**: Choose specific brands and models
    3. **View Results**: Explore specifications, charts, trade-offs, and recommendations
    4. **Export Data**: Download comparison results as CSV
    
    ### Features:
    - 📊 Detailed specification tables
    - 📈 Interactive charts (bar and radar)
    - ⚖️ Trade-off analysis in plain English
    - 💡 Smart recommendations based on use case
    - 📥 Export functionality
    """)


def highlight_differences(row):
    """Highlight differences in the comparison table"""
    # Simple highlighting - can be enhanced
    return ['background-color: #f0f0f0' if pd.isna(val) or val == 'N/A' else '' for val in row]


if __name__ == "__main__":
    main()