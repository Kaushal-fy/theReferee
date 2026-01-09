# Project Structure

## Current Organization

```
TheReferee/
├── .kiro/
│   └── steering/          # AI assistant guidance documents
├── .vscode/
│   └── settings.json      # VS Code configuration
├── app.py                 # Main Streamlit application
├── utils/
│   ├── api_client.py      # Bikespecs API integration
│   ├── query_parser.py    # Natural language query processing
│   └── comparison.py      # Comparison logic and analysis
├── requirements.txt       # Python dependencies
└── README.md             # Project documentation
```

## Folder Conventions
- `.kiro/steering/` - AI assistant guidance documents
- `.vscode/` - VS Code specific configuration files
- `utils/` - Utility modules for API, parsing, and comparison logic
- Root level - Main application files and documentation

## File Naming
- `app.py` - Main Streamlit application entry point
- `api_client.py` - Bikespecs API integration utilities
- `query_parser.py` - Natural language processing utilities
- `comparison.py` - Motorcycle comparison and analysis logic

## Architecture Patterns
*To be defined as the project architecture emerges*

## Code Organization
- Keep related functionality grouped together
- Maintain clear separation of concerns
- Use consistent naming conventions throughout the project

## Notes
- Project structure will evolve as requirements become clear
- Maintain this document as new folders and conventions are established
- Follow established patterns once they are defined