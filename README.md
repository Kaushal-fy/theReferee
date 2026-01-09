# TheReferee - Motorcycle Comparison Application 🏍️

A Streamlit-based web application that allows users to compare motorcycles using natural language queries and real-time data from the Bikespecs API.

## Features

- **Natural Language Processing**: Type queries like "Compare Honda CBR 150 vs Yamaha R15 for city commuting"
- **Real-time API Integration**: Fetches live motorcycle specifications from Bikespecs API
- **Interactive Visualizations**: Bar charts and radar charts for visual comparison
- **Trade-off Analysis**: Plain English explanations of bike differences and trade-offs
- **Smart Recommendations**: Context-aware suggestions based on use case
- **Export Functionality**: Download comparison results as CSV
- **Comparison History**: Keep track of recent comparisons

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd TheReferee
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   streamlit run app.py
   ```

4. **Open your browser** and navigate to `http://localhost:8501`

## Usage

### Natural Language Queries

Type your comparison request in natural language:

- "Compare Honda CBR 150 vs Yamaha R15 for city commuting"
- "Which bike is better for long rides, Honda CBR 600 or Enfield Bullet 350?"
- "Compare bikes from Honda with engine > 150cc"
- "Show me Yamaha vs Kawasaki sport bikes under 200cc"

### Manual Selection

Use the enhanced manual selection interface:
1. **Dynamic Brand/Model Selection**: Select a brand and the model dropdown automatically populates with available models
2. **Multi-Bike Comparison**: Compare 2-5 motorcycles simultaneously
3. **Dynamic Management**: Add or remove bikes from comparison on the fly
4. **Visual Feedback**: See selected bikes summary before comparison
5. **Reset Functionality**: Clear all selections with one click

### Features Overview

#### 📊 Specifications Tab
- Side-by-side comparison table
- All key motorcycle specifications
- Export to CSV functionality

#### 📈 Charts Tab
- Interactive bar charts for numeric comparisons
- Radar charts for multi-dimensional analysis
- Customizable metric selection

#### ⚖️ Trade-offs Tab
- Plain English analysis of differences
- Context-aware comparisons
- Use-case specific insights

#### 💡 Recommendation Tab
- Smart recommendations based on specifications
- Use-case tailored suggestions
- Overall best choice identification

## Sample Queries for Testing

```
"Compare Honda CBR 150 vs Yamaha R15 for city commuting"
"Which is better for long rides, Honda CBR 600 or Enfield Bullet 350?"
"Compare bikes from Honda and Enfield with engine 150-600cc"
"Show me sport bikes under 200cc from Japanese brands"
"Which bike has better fuel efficiency, Bajaj Pulsar or TVS Apache?"
```

## Technology Stack

- **Frontend**: Streamlit
- **API Integration**: Requests library
- **Data Processing**: Pandas
- **Visualization**: Plotly
- **Natural Language Processing**: Custom regex-based parser

## Project Structure

```
TheReferee/
├── app.py                 # Main Streamlit application
├── utils/
│   ├── api_client.py      # Bikespecs API integration
│   ├── query_parser.py    # Natural language query processing
│   └── comparison.py      # Comparison logic and analysis
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
└── .kiro/
    └── steering/         # AI assistant guidance documents
```

## API Integration

The application integrates with the Bikespecs.org API:
- **Base URL**: `https://www.bikespecs.org/api/v1`
- **Endpoints**: `/bikes/{brand}/{model}`
- **Features**: Automatic URL encoding, error handling, timeout management
- **Data Format**: JSON response with comprehensive motorcycle specifications

## Development

### Adding New Features

1. **New Query Types**: Extend `query_parser.py` with additional regex patterns
2. **Additional APIs**: Modify `api_client.py` to support multiple data sources
3. **Enhanced Comparisons**: Update `comparison.py` with new analysis logic
4. **UI Improvements**: Modify `app.py` for new interface elements

### Code Organization

- **Separation of Concerns**: Each utility module handles specific functionality
- **Error Handling**: Comprehensive error handling throughout the application
- **Extensibility**: Modular design allows easy feature additions
- **Performance**: Efficient API calls with caching and timeout management

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Bikespecs.org API for providing comprehensive motorcycle specification data
- Streamlit team for the excellent web framework
- Plotly for interactive visualization capabilities

## Support

For issues, questions, or contributions, please open an issue on the GitHub repository.