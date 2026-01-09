"""
Natural language query parser for motorcycle comparison queries
"""
import re
from typing import Dict, List, Tuple, Optional


class QueryParser:
    
    def __init__(self):
        # Common motorcycle brands
        self.brands = [
            'honda', 'yamaha', 'kawasaki', 'suzuki', 'ducati', 'bmw', 'ktm',
            'harley', 'harley-davidson', 'royal enfield', 'enfield', 'bajaj',
            'tvs', 'hero', 'mahindra', 'triumph', 'aprilia', 'benelli'
        ]
        
        # Common comparison keywords
        self.comparison_keywords = [
            'compare', 'vs', 'versus', 'against', 'better', 'difference',
            'which', 'best', 'recommend'
        ]
        
        # Use case keywords
        self.use_cases = {
            'city': ['city', 'urban', 'commuting', 'traffic', 'daily'],
            'highway': ['highway', 'long rides', 'touring', 'long distance'],
            'sport': ['sport', 'racing', 'track', 'performance', 'speed'],
            'offroad': ['offroad', 'adventure', 'dirt', 'trail']
        }
    
    def parse_query(self, query: str) -> Dict:
        """
        Parse natural language query to extract comparison parameters
        
        Args:
            query: Natural language query string
            
        Returns:
            Dictionary containing parsed query components
        """
        query_lower = query.lower()
        
        result = {
            'bikes': [],
            'brands': [],
            'engine_range': None,
            'use_case': None,
            'comparison_type': 'specs'
        }
        
        # Extract bike models and brands
        bikes = self._extract_bikes(query_lower)
        result['bikes'] = bikes
        
        # Extract standalone brands
        brands = self._extract_brands(query_lower)
        result['brands'] = list(set(brands) - set([bike['brand'] for bike in bikes]))
        
        # Extract engine size range
        engine_range = self._extract_engine_range(query_lower)
        result['engine_range'] = engine_range
        
        # Extract use case
        use_case = self._extract_use_case(query_lower)
        result['use_case'] = use_case
        
        return result
    
    def _extract_bikes(self, query: str) -> List[Dict]:
        """Extract specific bike models from query"""
        bikes = []
        
        # Enhanced patterns for "Brand Model" combinations
        patterns = [
            # Honda patterns
            r'(honda)\s+(cbr\s*\d+[a-z]*|cb\s*\d+[a-z]*|crf\s*\d+[a-z]*)',
            
            # Yamaha patterns  
            r'(yamaha)\s+(r\d+[a-z]*|fz\s*\d+[a-z]*|mt\s*\d+[a-z]*|yzf\s*\d+[a-z]*)',
            
            # Kawasaki patterns
            r'(kawasaki)\s+(ninja\s*\d+[a-z]*|z\s*\d+[a-z]*|zx\s*\d+[a-z]*)',
            
            # Suzuki patterns
            r'(suzuki)\s+(gsx-?r?\s*\d+[a-z]*|gixxer\s*\d+[a-z]*|v-?strom\s*\d+[a-z]*)',
            
            # Royal Enfield patterns
            r'(royal\s*enfield|enfield)\s+(bullet\s*\d+[a-z]*|classic\s*\d+[a-z]*|himalayan|interceptor\s*\d+[a-z]*|continental\s*gt\s*\d+[a-z]*)',
            
            # KTM patterns - Fixed to handle both "Duke 250" and "250 Duke"
            r'(ktm)\s+(duke\s*\d+[a-z]*|\d+\s*duke|rc\s*\d+[a-z]*|\d+\s*rc|\d+\s*super\s*duke)',
            
            # Bajaj patterns
            r'(bajaj)\s+(pulsar\s*\d+[a-z]*|dominar\s*\d+[a-z]*|ns\s*\d+[a-z]*)',
            
            # TVS patterns
            r'(tvs)\s+(apache\s*\d+[a-z]*|ntorq\s*\d+[a-z]*|jupiter\s*\d+[a-z]*)',
            
            # Hero patterns
            r'(hero)\s+(splendor\s*\d+[a-z]*|xtreme\s*\d+[a-z]*)',
            
            # Ducati patterns
            r'(ducati)\s+(panigale\s*v?\d+[a-z]*|monster\s*\d+[a-z]*|scrambler\s*\d+[a-z]*|multistrada\s*\d+[a-z]*)',
            
            # BMW patterns
            r'(bmw)\s+(g\s*\d+\s*[a-z]*|s\s*\d+\s*[a-z]*|r\s*\d+\s*[a-z]*|f\s*\d+\s*[a-z]*)'
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, query)
            for match in matches:
                brand = match[0].strip()
                model = match[1].strip()
                
                # Handle special brand cases
                if brand.lower() in ['enfield', 'royal enfield']:
                    brand = 'Royal Enfield'
                elif brand.lower() == 'ktm':
                    brand = 'KTM'
                elif brand.lower() == 'bmw':
                    brand = 'BMW'
                elif brand.lower() == 'tvs':
                    brand = 'TVS'
                else:
                    brand = brand.title()
                
                # Clean up model formatting
                model = self._clean_model_name(model)
                
                bikes.append({
                    'brand': brand,
                    'model': model
                })
        
        return bikes
    
    def _clean_model_name(self, model: str) -> str:
        """Clean and format model name"""
        model = model.strip().upper()
        
        # Handle specific model formatting
        model_mappings = {
            # KTM models
            'DUKE 250': 'Duke 250',
            '250 DUKE': 'Duke 250',
            'DUKE 390': 'Duke 390', 
            '390 DUKE': 'Duke 390',
            'RC 200': 'RC 200',
            '200 RC': 'RC 200',
            'RC 390': 'RC 390',
            '390 RC': 'RC 390',
            
            # Yamaha models
            'R15': 'R15',
            'R25': 'R25', 
            'R6': 'R6',
            'R1': 'R1',
            
            # Honda models
            'CBR 150': 'CBR 150',
            'CBR 250': 'CBR 250',
            'CBR 600': 'CBR 600',
            'CBR 1000': 'CBR 1000',
            
            # Add more mappings as needed
        }
        
        return model_mappings.get(model, model.title())
    
    def _extract_brands(self, query: str) -> List[str]:
        """Extract brand names from query"""
        found_brands = []
        
        for brand in self.brands:
            if brand in query:
                # Handle special cases
                if brand == 'enfield' and 'royal enfield' in query:
                    found_brands.append('Royal Enfield')
                elif brand == 'royal enfield':
                    found_brands.append('Royal Enfield')
                elif brand == 'harley-davidson' or brand == 'harley':
                    found_brands.append('Harley-Davidson')
                else:
                    found_brands.append(brand.title())
        
        return list(set(found_brands))
    
    def _extract_engine_range(self, query: str) -> Optional[Tuple[int, int]]:
        """Extract engine size range from query"""
        # Pattern for engine size ranges like "150-600cc" or "engine > 150cc"
        range_patterns = [
            r'(\d+)\s*-\s*(\d+)\s*cc',
            r'engine\s*>\s*(\d+)\s*cc',
            r'above\s*(\d+)\s*cc',
            r'over\s*(\d+)\s*cc',
            r'(\d+)\s*cc\s*to\s*(\d+)\s*cc'
        ]
        
        for pattern in range_patterns:
            match = re.search(pattern, query)
            if match:
                if len(match.groups()) == 2:
                    return (int(match.group(1)), int(match.group(2)))
                else:
                    return (int(match.group(1)), 2000)  # Default upper limit
        
        # Single engine size
        single_pattern = r'(\d+)\s*cc'
        match = re.search(single_pattern, query)
        if match:
            cc = int(match.group(1))
            return (cc - 50, cc + 50)  # Range around the specified size
        
        return None
    
    def _extract_use_case(self, query: str) -> Optional[str]:
        """Extract use case from query"""
        for use_case, keywords in self.use_cases.items():
            for keyword in keywords:
                if keyword in query:
                    return use_case
        return None


# Create a singleton instance
query_parser = QueryParser()