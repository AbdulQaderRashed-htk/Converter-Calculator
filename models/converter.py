import math

class UnitConverter:
    def __init__(self, currency_manager):
        self.currency_manager = currency_manager
    
    def convert(self, value, from_unit, to_unit, category, subcategory):
        if category == "Currency & Crypto":
            if subcategory == "Fiat Currency":
                return self.currency_manager.convert_currency(value, from_unit, to_unit)
            else:  # Cryptocurrency
                return self.currency_manager.convert_crypto(value, from_unit, to_unit)
        else:
            return self.convert_standard(value, from_unit, to_unit, category, subcategory)
    
    def convert_standard(self, value, from_unit, to_unit, category, subcategory):
        # Conversion logic for standard units
        
        # Convert to base unit first
        base_value = self.to_base_unit(value, from_unit, subcategory)
        
        # Convert from base to target unit
        return self.from_base_unit(base_value, to_unit, subcategory)
    
    def to_base_unit(self, value, from_unit, subcategory):
        """Convert any unit to its base unit (e.g., meters for length)"""
        conversions = {
            "Length/Distance": {
                "Meter": lambda x: x,
                "Kilometer": lambda x: x * 1000,
                "Centimeter": lambda x: x / 100,
                "Inch": lambda x: x * 0.0254,
                # ... other length conversions
            },
            "Weight/Mass": {
                "Kilogram": lambda x: x,
                "Gram": lambda x: x / 1000,
                # ... other weight conversions
            },
        }
        
        try:
            return conversions[subcategory][from_unit](value)
        except KeyError:
            raise ValueError(f"Unsupported conversion from {from_unit} in {subcategory}")
    
    def from_base_unit(self, base_value, to_unit, subcategory):
        """Convert from base unit to target unit"""
        conversions = {
            "Length/Distance": {
                "Meter": lambda x: x,
                "Kilometer": lambda x: x / 1000,
                "Centimeter": lambda x: x * 100,
                # ... other length conversions
            },
            # ... other categories
        }
        
        try:
            return conversions[subcategory][to_unit](base_value)
        except KeyError:
            raise ValueError(f"Unsupported conversion to {to_unit} in {subcategory}")