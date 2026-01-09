"""
Bikespecs API client for fetching motorcycle data
"""
import requests
from urllib.parse import quote
import streamlit as st
from typing import Dict, Optional, List
import re


class BikespecsAPI:
    BASE_URL = "https://www.bikespecs.org/api/v1"
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'TheReferee-MotorcycleComparison/1.0'
        })
    
    def get_bike_specs(self, brand: str, model: str) -> Optional[Dict]:
        """
        Fetch motorcycle specifications from Bikespecs API
        
        Args:
            brand: Motorcycle brand (e.g., 'Honda', 'Yamaha')
            model: Motorcycle model (e.g., 'CBR 150', 'R15')
            
        Returns:
            Dictionary containing bike specifications or None if not found
        """
        try:
            # URL encode brand and model to handle spaces and special characters
            encoded_brand = quote(brand.strip())
            encoded_model = quote(model.strip())
            
            url = f"{self.BASE_URL}/bikes/{encoded_brand}/{encoded_model}"
            
            response = self.session.get(url, timeout=15)
            response.raise_for_status()
            
            data = response.json()
            
            # Handle the bikespecs.org response format
            if data.get('success') and data.get('data'):
                bike_data = data['data']
                # Normalize the data structure for our application
                normalized_data = self._normalize_bike_data(bike_data)
                return normalized_data
            else:
                st.warning(f"No data found for {brand} {model}")
                return None
            
        except requests.exceptions.RequestException as e:
            st.error(f"API Error for {brand} {model}: {str(e)}")
            return None
        except Exception as e:
            st.error(f"Unexpected error: {str(e)}")
            return None
    
    def search_bikes_by_brand(self, brand: str, min_engine: int = 0, max_engine: int = 2000) -> List[Dict]:
        """
        Search for bikes by brand with engine size filter
        Note: bikespecs.org API requires specific model names, so this method
        tries common models for each brand
        
        Args:
            brand: Motorcycle brand
            min_engine: Minimum engine size in cc
            max_engine: Maximum engine size in cc
            
        Returns:
            List of bike dictionaries matching criteria
        """
        # Common models for each brand (expanded list)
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
        
        models = brand_models.get(brand, [])
        found_bikes = []
        
        for model in models:
            bike_data = self.get_bike_specs(brand, model)
            if bike_data:
                engine_cc = self._extract_engine_cc(bike_data)
                if min_engine <= engine_cc <= max_engine:
                    found_bikes.append(bike_data)
        
        return found_bikes
    
    def _normalize_bike_data(self, bike_data: Dict) -> Dict:
        """
        Normalize bikespecs.org data format to our application format
        
        Args:
            bike_data: Raw data from bikespecs.org API
            
        Returns:
            Normalized data dictionary
        """
        specs = bike_data.get('specs', {})
        
        # Extract and normalize key specifications
        normalized = {
            'brand': bike_data.get('brand', ''),
            'model': bike_data.get('model', ''),
            'full_model_name': bike_data.get('fullModelName', ''),
            'category': bike_data.get('category', ''),
            'year': bike_data.get('year', ''),
            'images': bike_data.get('images', [])
        }
        
        # Parse engine specifications
        displacement = self._extract_value_from_spec(specs.get('Engine and transmission - Displacement', ''))
        normalized['engine_displacement'] = displacement
        
        power = self._extract_value_from_spec(specs.get('Engine and transmission - Power', ''))
        normalized['max_power'] = power
        
        torque = self._extract_value_from_spec(specs.get('Engine and transmission - Torque', ''))
        normalized['max_torque'] = torque
        
        fuel_consumption = self._extract_value_from_spec(specs.get('Engine and transmission - Fuel consumption', ''))
        # Convert fuel consumption to mileage (kmpl)
        if fuel_consumption and fuel_consumption != 'N/A':
            try:
                # Convert from l/100km to kmpl
                mileage = 100 / float(fuel_consumption)
                normalized['mileage'] = round(mileage, 1)
            except:
                normalized['mileage'] = 'N/A'
        else:
            normalized['mileage'] = 'N/A'
        
        # Parse weight and dimensions
        weight = self._extract_value_from_spec(specs.get('Weight and dimentions - Wet weight', ''))
        normalized['kerb_weight'] = weight
        
        seat_height = self._extract_value_from_spec(specs.get('Weight and dimentions - Saddle height', ''))
        normalized['seat_height'] = seat_height
        
        wheelbase = self._extract_value_from_spec(specs.get('Weight and dimentions - Wheelbase', ''))
        normalized['wheelbase'] = wheelbase
        
        ground_clearance = self._extract_value_from_spec(specs.get('Weight and dimentions - Ground clearance', ''))
        normalized['ground_clearance'] = ground_clearance
        
        fuel_tank = self._extract_value_from_spec(specs.get('Weight and dimentions - Fuel tank', ''))
        normalized['fuel_tank_capacity'] = fuel_tank
        
        # Parse frame and brakes
        normalized['front_brake'] = specs.get('Frame, dampers, brakes and wheels - Front brakes', 'N/A')
        normalized['rear_brake'] = specs.get('Frame, dampers, brakes and wheels - Rear brakes', 'N/A')
        normalized['front_suspension'] = specs.get('Frame, dampers, brakes and wheels - Front dampers', 'N/A')
        normalized['rear_suspension'] = specs.get('Frame, dampers, brakes and wheels - Rear dampers', 'N/A')
        
        # Add gearbox info
        normalized['gearbox'] = specs.get('Engine and transmission - Gearbox', 'N/A')
        
        # Add top speed if available (not in the sample but might be in other models)
        normalized['top_speed'] = 'N/A'
        
        # Add price (not available in this API)
        normalized['price'] = 'N/A'
        
        return normalized
    
    def _extract_value_from_spec(self, spec_string: str) -> str:
        """
        Extract numeric value from specification string
        
        Args:
            spec_string: Specification string like "599.0 ccm (36.55 cubic inches)"
            
        Returns:
            Extracted numeric value as string
        """
        if not spec_string or spec_string == 'N/A':
            return 'N/A'
        
        # Extract first numeric value from the string
        match = re.search(r'(\d+\.?\d*)', spec_string)
        if match:
            return match.group(1)
        
        return 'N/A'
    
    def _extract_engine_cc(self, bike_data: Dict) -> int:
        """Extract engine displacement in cc from bike data"""
        try:
            # Try to get engine displacement from normalized data
            engine_displacement = bike_data.get('engine_displacement', '0')
            
            if isinstance(engine_displacement, (int, float)):
                return int(engine_displacement)
            elif isinstance(engine_displacement, str) and engine_displacement != 'N/A':
                # Extract numeric value from string
                match = re.search(r'(\d+)', engine_displacement)
                if match:
                    return int(match.group(1))
            
            return 0
        except:
            return 0


# Create a singleton instance
api_client = BikespecsAPI()