"""
Vehicle Data Models
Defines the structure of vehicle data and states
"""

from dataclasses import dataclass, field
from typing import Dict, Any, Optional
from datetime import datetime
import json

@dataclass
class VehicleStatus:
    """Main vehicle status model"""
    # Engine & Power
    engine_running: bool = False
    battery_level: float = 100.0
    charging_status: bool = False
    
    # Movement
    speed: float = 0.0
    acceleration: float = 0.0
    gear: str = "P"  # P, R, N, D
    
    # Doors & Security
    doors_locked: bool = True
    door_states: Dict[str, bool] = field(default_factory=lambda: {
        "driver": False,
        "passenger": False,
        "rear_left": False,
        "rear_right": False,
        "trunk": False
    })
    
    # Climate
    ac_temperature: float = 22.0
    ac_running: bool = False
    
    # Safety
    seatbelt_status: Dict[str, bool] = field(default_factory=lambda: {
        "driver": False,
        "passenger": False,
        "rear_left": False,
        "rear_right": False
    })
    
    # Location
    latitude: float = 0.0
    longitude: float = 0.0
    
    # System
    last_updated: datetime = field(default_factory=datetime.now)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for serialization"""
        data = {
            "engine_running": self.engine_running,
            "battery_level": self.battery_level,
            "charging_status": self.charging_status,
            "speed": self.speed,
            "acceleration": self.acceleration,
            "gear": self.gear,
            "doors_locked": self.doors_locked,
            "door_states": self.door_states,
            "ac_temperature": self.ac_temperature,
            "ac_running": self.ac_running,
            "seatbelt_status": self.seatbelt_status,
            "latitude": self.latitude,
            "longitude": self.longitude,
            "last_updated": self.last_updated.isoformat()
        }
        return data
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'VehicleStatus':
        """Create from dictionary"""
        if 'last_updated' in data and isinstance(data['last_updated'], str):
            data['last_updated'] = datetime.fromisoformat(data['last_updated'])
        return cls(**data)

@dataclass
class VehicleCommand:
    """Command to send to vehicle"""
    command_type: str  # "door", "engine", "climate", etc.
    action: str  # "open", "close", "start", "stop", etc.
    parameters: Dict[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=datetime.now)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "command_type": self.command_type,
            "action": self.action,
            "parameters": self.parameters,
            "timestamp": self.timestamp.isoformat()
        }
