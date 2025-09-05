# Utility functions for the RoadX app

import json
import os
from datetime import datetime
from typing import Dict, Any, Optional

def save_settings(settings: Dict[str, Any], filename: str = "settings.json") -> bool:
    """Save app settings to file"""
    try:
        with open(filename, 'w') as f:
            json.dump(settings, f, indent=2)
        return True
    except Exception as e:
        print(f"Error saving settings: {e}")
        return False

def load_settings(filename: str = "settings.json") -> Dict[str, Any]:
    """Load app settings from file"""
    try:
        if os.path.exists(filename):
            with open(filename, 'r') as f:
                return json.load(f)
    except Exception as e:
        print(f"Error loading settings: {e}")
    
    # Return default settings
    return {
        "theme": "dark",
        "units": "metric",
        "auto_lock_doors": True,
        "emergency_contacts": [],
        "preferred_temperature": 22.0
    }

def format_time(timestamp: Optional[datetime] = None) -> str:
    """Format datetime for display"""
    if timestamp is None:
        timestamp = datetime.now()
    return timestamp.strftime("%H:%M:%S")

def format_date(timestamp: Optional[datetime] = None) -> str:
    """Format date for display"""
    if timestamp is None:
        timestamp = datetime.now()
    return timestamp.strftime("%Y-%m-%d")

def validate_temperature(temp: float) -> bool:
    """Validate temperature range"""
    return 16.0 <= temp <= 30.0

def validate_speed(speed: float) -> bool:
    """Validate speed range"""
    return 0.0 <= speed <= 200.0

def get_battery_status_color(battery_level: float) -> tuple:
    """Get color for battery level display"""
    if battery_level > 50:
        return (0, 1, 0, 1)  # Green
    elif battery_level > 20:
        return (1, 1, 0, 1)  # Yellow
    else:
        return (1, 0, 0, 1)  # Red

def get_speed_status_color(speed: float) -> tuple:
    """Get color for speed display based on safety"""
    if speed > 80:
        return (1, 0, 0, 1)  # Red - dangerous
    elif speed > 60:
        return (1, 0.5, 0, 1)  # Orange - caution
    else:
        return (0, 1, 0, 1)  # Green - safe
