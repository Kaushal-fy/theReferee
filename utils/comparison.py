"""
Motorcycle comparison logic and analysis
"""
import pandas as pd
from typing import Dict, List, Optional
import streamlit as st


class MotorcycleComparator:
    
    def __init__(self):
        # Key specifications for comparison
        self.key_specs = [
            'engine_displacement', 'max_power', 'max_torque', 'kerb_weight',
            'fuel_tank_capacity', 'mileage', 'top_speed', 'seat_height',
            'ground_clearance', 'wheelbase', 'front_brake', 'rear_brake',
            'front_suspension', 'rear_suspension', 'price'
        ]
        
        # Spec display names
        self.spec_names = {
            'engine_displacement': 'Engine (cc)',
            'max_power': 'Max Power (bhp)',
            'max_torque': 'Max Torque (Nm)',
            'kerb_weight': 'Weight (kg)',
            'fuel_tank_capacity': 'Fuel Tank (L)',
            'mileage': 'Mileage (kmpl)',
            'top_speed': 'Top Speed (kmph)',
            'seat_height': 'Seat Height (mm)',
            'ground_clearance': 'Ground Clearance (mm)',
            'wheelbase': 'Wheelbase (mm)',
            'front_brake': 'Front Brake',
            'rear_brake': 'Rear Brake',
            'front_suspension': 'Front Suspension',
            'rear_suspension': 'Rear Suspension',
            'price': 'Price (₹)'
        }
    
    def create_comparison_table(self, bikes_data: List[Dict]) -> pd.DataFrame:
        """
        Create a comparison table from bike data
        
        Args:
            bikes_data: List of bike specification dictionaries
            
        Returns:
            Pandas DataFrame with comparison data
        """
        if not bikes_data:
            return pd.DataFrame()
        
        comparison_data = {}
        
        for bike in bikes_data:
            bike_name = f"{bike.get('brand', 'Unknown')} {bike.get('model', 'Unknown')}"
            comparison_data[bike_name] = {}
            
            for spec in self.key_specs:
                value = self._extract_spec_value(bike, spec)
                comparison_data[bike_name][self.spec_names.get(spec, spec)] = value
        
        df = pd.DataFrame(comparison_data).T
        return df
    
    def generate_trade_offs(self, bikes_data: List[Dict], use_case: Optional[str] = None) -> List[str]:
        """
        Generate trade-off analysis in plain English
        
        Args:
            bikes_data: List of bike specification dictionaries
            use_case: Specific use case for tailored analysis
            
        Returns:
            List of trade-off statements
        """
        if len(bikes_data) < 2:
            return ["Need at least 2 bikes for comparison"]
        
        trade_offs = []
        
        # Compare key metrics
        for i in range(len(bikes_data)):
            for j in range(i + 1, len(bikes_data)):
                bike1 = bikes_data[i]
                bike2 = bikes_data[j]
                
                bike1_name = f"{bike1.get('brand', 'Unknown')} {bike1.get('model', 'Unknown')}"
                bike2_name = f"{bike2.get('brand', 'Unknown')} {bike2.get('model', 'Unknown')}"
                
                # Engine comparison
                engine1 = self._extract_numeric_value(bike1, 'engine_displacement')
                engine2 = self._extract_numeric_value(bike2, 'engine_displacement')
                
                if engine1 and engine2:
                    if engine1 > engine2:
                        trade_offs.append(f"{bike1_name} has a larger {engine1}cc engine vs {bike2_name}'s {engine2}cc, providing more power but potentially lower fuel efficiency")
                    elif engine2 > engine1:
                        trade_offs.append(f"{bike2_name} has a larger {engine2}cc engine vs {bike1_name}'s {engine1}cc, providing more power but potentially lower fuel efficiency")
                
                # Weight comparison
                weight1 = self._extract_numeric_value(bike1, 'kerb_weight')
                weight2 = self._extract_numeric_value(bike2, 'kerb_weight')
                
                if weight1 and weight2:
                    if weight1 < weight2:
                        trade_offs.append(f"{bike1_name} is lighter ({weight1}kg vs {weight2}kg), making it more agile and fuel-efficient")
                    elif weight2 < weight1:
                        trade_offs.append(f"{bike2_name} is lighter ({weight2}kg vs {weight1}kg), making it more agile and fuel-efficient")
                
                # Power comparison
                power1 = self._extract_numeric_value(bike1, 'max_power')
                power2 = self._extract_numeric_value(bike2, 'max_power')
                
                if power1 and power2:
                    if power1 > power2:
                        trade_offs.append(f"{bike1_name} produces more power ({power1} bhp vs {power2} bhp), better for performance riding")
                    elif power2 > power1:
                        trade_offs.append(f"{bike2_name} produces more power ({power2} bhp vs {power1} bhp), better for performance riding")
                
                # Fuel efficiency comparison
                mileage1 = self._extract_numeric_value(bike1, 'mileage')
                mileage2 = self._extract_numeric_value(bike2, 'mileage')
                
                if mileage1 and mileage2:
                    if mileage1 > mileage2:
                        trade_offs.append(f"{bike1_name} offers better fuel efficiency ({mileage1} kmpl vs {mileage2} kmpl), ideal for daily commuting")
                    elif mileage2 > mileage1:
                        trade_offs.append(f"{bike2_name} offers better fuel efficiency ({mileage2} kmpl vs {mileage1} kmpl), ideal for daily commuting")
        
        # Add use-case specific recommendations
        if use_case:
            trade_offs.extend(self._get_use_case_recommendations(bikes_data, use_case))
        
        return trade_offs[:10]  # Limit to top 10 trade-offs
    
    def get_recommendation(self, bikes_data: List[Dict], use_case: Optional[str] = None) -> str:
        """
        Generate a recommendation based on bike specs and use case
        
        Args:
            bikes_data: List of bike specification dictionaries
            use_case: Specific use case for recommendation
            
        Returns:
            Recommendation string
        """
        if not bikes_data:
            return "No bikes to compare"
        
        if len(bikes_data) == 1:
            bike = bikes_data[0]
            bike_name = f"{bike.get('brand', 'Unknown')} {bike.get('model', 'Unknown')}"
            return f"{bike_name} specifications retrieved successfully"
        
        # Score bikes based on use case
        scores = {}
        
        for bike in bikes_data:
            bike_name = f"{bike.get('brand', 'Unknown')} {bike.get('model', 'Unknown')}"
            score = self._calculate_bike_score(bike, use_case)
            scores[bike_name] = score
        
        # Find the best bike
        best_bike = max(scores, key=scores.get)
        
        if use_case:
            return f"For {use_case} riding, **{best_bike}** appears to be the better choice based on the specifications"
        else:
            return f"Based on overall specifications, **{best_bike}** has the best balance of features"
    
    def _extract_spec_value(self, bike: Dict, spec: str) -> str:
        """Extract and format specification value"""
        value = bike.get(spec, 'N/A')
        
        if value == 'N/A' or value is None:
            return 'N/A'
        
        # Handle different data types
        if isinstance(value, (int, float)):
            return str(value)
        elif isinstance(value, str):
            return value.strip()
        else:
            return str(value)
    
    def _extract_numeric_value(self, bike: Dict, spec: str) -> Optional[float]:
        """Extract numeric value from specification"""
        value = bike.get(spec)
        
        if value is None:
            return None
        
        if isinstance(value, (int, float)):
            return float(value)
        
        if isinstance(value, str):
            # Extract numeric value from string
            import re
            match = re.search(r'(\d+\.?\d*)', value)
            if match:
                return float(match.group(1))
        
        return None
    
    def _calculate_bike_score(self, bike: Dict, use_case: Optional[str]) -> float:
        """Calculate a score for the bike based on use case"""
        score = 0.0
        
        # Base scoring
        power = self._extract_numeric_value(bike, 'max_power') or 0
        weight = self._extract_numeric_value(bike, 'kerb_weight') or 200
        mileage = self._extract_numeric_value(bike, 'mileage') or 30
        
        # Power-to-weight ratio
        if weight > 0:
            score += (power / weight) * 10
        
        # Use case specific scoring
        if use_case == 'city':
            score += mileage * 2  # Prioritize fuel efficiency
            score -= (weight - 150) * 0.1  # Prefer lighter bikes
        elif use_case == 'highway':
            score += power * 2  # Prioritize power
            tank_capacity = self._extract_numeric_value(bike, 'fuel_tank_capacity') or 10
            score += tank_capacity * 1.5  # Prefer larger fuel tanks
        elif use_case == 'sport':
            score += power * 3  # Heavily prioritize power
            score -= (weight - 150) * 0.2  # Prefer lighter bikes
        
        return score
    
    def _get_use_case_recommendations(self, bikes_data: List[Dict], use_case: str) -> List[str]:
        """Get use case specific recommendations"""
        recommendations = []
        
        if use_case == 'city':
            recommendations.append("For city commuting, consider fuel efficiency, weight, and ease of handling in traffic")
        elif use_case == 'highway':
            recommendations.append("For highway riding, prioritize power, comfort, and fuel tank capacity for long distances")
        elif use_case == 'sport':
            recommendations.append("For sport riding, focus on power-to-weight ratio, handling, and braking performance")
        elif use_case == 'offroad':
            recommendations.append("For off-road adventures, consider ground clearance, suspension travel, and durability")
        
        return recommendations


# Create a singleton instance
comparator = MotorcycleComparator()