"""
Vehicle Control Service
Main service layer for vehicle operations with connectivity and sensors
"""

from typing import Dict, Any, Callable, Optional
import logging
from roadx.core.hardware import VehicleSimulator
from roadx.core.connectivity import WirelessSimulator, SensorSimulator, AutoBrakingSystem
from roadx.models.vehicle import VehicleStatus, VehicleCommand

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class VehicleService:
    """
    Enhanced vehicle service with wireless connectivity and sensor integration
    This simulates a complete automotive control system
    """
    
    def __init__(self):
        # Initialize hardware abstraction layer
        self.hardware = VehicleSimulator()
        self.status_callbacks: Dict[str, Callable] = {}
        
        # Initialize connectivity and sensors
        self.wireless = WirelessSimulator()
        self.sensors = SensorSimulator()
        self.auto_braking = AutoBrakingSystem(self)
        
        # Start all simulations
        self.hardware.start_simulation()
        self.wireless.start_connectivity_simulation()
        self.sensors.start_sensor_simulation()
        
        # Register for hardware status updates
        self.hardware.register_callback("service", self._on_hardware_status_update)
        
        # Register for sensor updates (for auto-braking)
        self.sensors.register_callback("auto_braking", self.auto_braking.process_sensor_data)
        
        # Register for connectivity events
        self.wireless.register_callback("service", self._on_connectivity_event)
        
        # Store additional status data
        self.connectivity_status = {}
        self.sensor_data = {}
        
    def _on_hardware_status_update(self, status: VehicleStatus):
        """Handle hardware status updates"""
        # Notify all UI callbacks
        for callback_name, callback in self.status_callbacks.items():
            try:
                callback(status)
            except Exception as e:
                logger.error(f"Error in callback {callback_name}: {e}")
                
    def _on_connectivity_event(self, event_type: str, data: Dict[str, Any]):
        """Handle connectivity events"""
        self.connectivity_status = data
        logger.info(f"Connectivity event: {event_type}")
        
        # Notify UI about connectivity changes
        for callback_name, callback in self.status_callbacks.items():
            try:
                # Send connectivity data to UI
                if hasattr(callback, '__name__') and 'connectivity' in callback.__name__:
                    callback(event_type, data)
            except Exception as e:
                logger.error(f"Connectivity callback error: {e}")
                
    def register_status_callback(self, name: str, callback: Callable):
        """Register a callback for status updates"""
        self.status_callbacks[name] = callback
        
    def unregister_status_callback(self, name: str):
        """Unregister a status callback"""
        if name in self.status_callbacks:
            del self.status_callbacks[name]
            
    def get_vehicle_status(self) -> VehicleStatus:
        """Get current vehicle status"""
        return self.hardware.get_status()
        
    def get_connectivity_status(self) -> Dict[str, Any]:
        """Get current connectivity status"""
        return self.wireless.get_status()
        
    def get_sensor_data(self) -> Dict[str, Any]:
        """Get current sensor readings"""
        return self.sensors.get_sensor_data()
        
    # Connectivity Methods
    def connect_wifi(self, ssid: str = "VehicleNet") -> bool:
        """Connect to WiFi network"""
        success = self.wireless.connect_wifi(ssid)
        if success:
            logger.info(f"WiFi connected to {ssid}")
        return success
        
    def pair_bluetooth(self, device: str = "Vehicle-ECU") -> bool:
        """Pair with Bluetooth device"""
        success = self.wireless.pair_bluetooth(device)
        if success:
            logger.info(f"Bluetooth paired with {device}")
        return success
        
    def send_wireless_command(self, command: VehicleCommand) -> bool:
        """Send command via wireless connection"""
        command_data = {
            'action': command.action,
            'type': command.command_type,
            'parameters': command.parameters,
            'timestamp': command.timestamp.isoformat()
        }
        return self.wireless.send_command(command_data)
        
    # Auto-Braking System Methods
    def enable_auto_braking(self) -> bool:
        """Enable automatic emergency braking"""
        self.auto_braking.enable()
        logger.info("Auto-braking system enabled")
        return True
        
    def disable_auto_braking(self) -> bool:
        """Disable automatic emergency braking"""
        self.auto_braking.disable()
        logger.info("Auto-braking system disabled")
        return True
        
    def set_auto_braking_sensitivity(self, sensitivity: float) -> bool:
        """Set auto-braking sensitivity (0.0 to 1.0)"""
        self.auto_braking.set_sensitivity(sensitivity)
        logger.info(f"Auto-braking sensitivity set to {sensitivity}")
        return True
        
    # Enhanced Engine Control Methods
    def start_engine(self) -> bool:
        """Start the vehicle engine with connectivity check"""
        # Check if we have connectivity for remote start
        connectivity = self.get_connectivity_status()
        
        command = VehicleCommand(
            command_type="engine",
            action="start"
        )
        
        # Try to send via wireless first, fallback to direct
        if connectivity.get('wifi_connected') or connectivity.get('bluetooth_connected'):
            wireless_success = self.send_wireless_command(command)
            if wireless_success:
                logger.info("Engine start command sent wirelessly")
        
        success = self.hardware.execute_command(command)
        if success:
            logger.info("Engine started successfully")
        else:
            logger.warning("Failed to start engine")
        return success
        
    def stop_engine(self) -> bool:
        """Stop the vehicle engine"""
        command = VehicleCommand(
            command_type="engine",
            action="stop"
        )
        success = self.hardware.execute_command(command)
        if success:
            logger.info("Engine stopped successfully")
        return success
        
    # Door Control Methods
    def open_door(self, door: str) -> bool:
        """Open a specific door"""
        command = VehicleCommand(
            command_type="door",
            action="open",
            parameters={"door": door}
        )
        success = self.hardware.execute_command(command)
        if success:
            logger.info(f"Door {door} opened successfully")
        return success
        
    def close_door(self, door: str) -> bool:
        """Close a specific door"""
        command = VehicleCommand(
            command_type="door",
            action="close",
            parameters={"door": door}
        )
        success = self.hardware.execute_command(command)
        if success:
            logger.info(f"Door {door} closed successfully")
        return success
        
    def lock_all_doors(self) -> bool:
        """Lock all doors"""
        command = VehicleCommand(
            command_type="door",
            action="lock_all"
        )
        success = self.hardware.execute_command(command)
        if success:
            logger.info("All doors locked successfully")
        return success
        
    def unlock_all_doors(self) -> bool:
        """Unlock all doors"""
        command = VehicleCommand(
            command_type="door",
            action="unlock_all"
        )
        success = self.hardware.execute_command(command)
        if success:
            logger.info("All doors unlocked successfully")
        return success
        
    # Climate Control Methods
    def set_temperature(self, temperature: float) -> bool:
        """Set AC temperature"""
        if not (16 <= temperature <= 30):
            logger.warning(f"Invalid temperature: {temperature}")
            return False
            
        command = VehicleCommand(
            command_type="climate",
            action="set_temperature",
            parameters={"temperature": temperature}
        )
        success = self.hardware.execute_command(command)
        if success:
            logger.info(f"Temperature set to {temperature}°C")
        return success
        
    def toggle_ac(self) -> bool:
        """Toggle air conditioning"""
        command = VehicleCommand(
            command_type="climate",
            action="toggle_ac"
        )
        success = self.hardware.execute_command(command)
        if success:
            logger.info("AC toggled successfully")
        return success
        
    # Transmission Control Methods
    def change_gear(self, gear: str) -> bool:
        """Change transmission gear"""
        if gear not in ["P", "R", "N", "D"]:
            logger.warning(f"Invalid gear: {gear}")
            return False
            
        command = VehicleCommand(
            command_type="gear",
            action="change",
            parameters={"gear": gear}
        )
        success = self.hardware.execute_command(command)
        if success:
            logger.info(f"Gear changed to {gear}")
        return success
        
    # Safety Methods
    def emergency_stop(self) -> bool:
        """Emergency stop - immediately stop engine and apply brakes"""
        logger.warning("EMERGENCY STOP ACTIVATED!")
        return self.stop_engine()
        
    def get_safety_status(self) -> Dict[str, Any]:
        """Get safety-related status information"""
        status = self.get_vehicle_status()
        return {
            "speed": status.speed,
            "doors_locked": status.doors_locked,
            "seatbelts": status.seatbelt_status,
            "engine_running": status.engine_running,
            "battery_level": status.battery_level
        }
        
    def shutdown(self):
        """Shutdown the service and all subsystems"""
        logger.info("Shutting down vehicle service")
        self.hardware.stop_simulation()
        self.wireless.stop_connectivity_simulation()
        self.sensors.stop_sensor_simulation()


# Global service instance
_vehicle_service = None

def get_vehicle_service() -> VehicleService:
    """Get the global vehicle service instance"""
    global _vehicle_service
    if _vehicle_service is None:
        _vehicle_service = VehicleService()
    return _vehicle_service
