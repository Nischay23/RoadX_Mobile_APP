"""
Vehicle Hardware Abstraction Layer
Simulates hardware interactions for development
"""

import random
import time
from typing import Dict, Any, Callable, Optional
from threading import Thread
import json
from roadx.models.vehicle import VehicleStatus, VehicleCommand

class VehicleSimulator:
    """
    Simulates vehicle hardware for development.
    In production, this would interface with actual ECU/CAN bus
    """
    
    def __init__(self):
        self.status = VehicleStatus()
        self.is_running = False
        self.callbacks: Dict[str, Callable] = {}
        self._simulation_thread: Optional[Thread] = None
        
    def start_simulation(self):
        """Start the vehicle simulation"""
        if not self.is_running:
            self.is_running = True
            self._simulation_thread = Thread(target=self._simulate_vehicle_data)
            self._simulation_thread.daemon = True
            self._simulation_thread.start()
            
    def stop_simulation(self):
        """Stop the vehicle simulation"""
        self.is_running = False
        if self._simulation_thread:
            self._simulation_thread.join()
            
    def _simulate_vehicle_data(self):
        """Simulate realistic vehicle data changes"""
        while self.is_running:
            # Simulate battery drain/charge
            if self.status.charging_status:
                self.status.battery_level = min(100.0, self.status.battery_level + 0.5)
            elif self.status.engine_running:
                self.status.battery_level = max(0.0, self.status.battery_level - 0.1)
            
            # Simulate speed changes
            if self.status.engine_running and self.status.gear == "D":
                # Simulate realistic speed changes
                if self.status.speed < 60:
                    self.status.speed += random.uniform(0, 2)
                elif self.status.speed > 80:
                    self.status.speed -= random.uniform(0, 1)
                else:
                    self.status.speed += random.uniform(-1, 1)
                self.status.speed = max(0, min(120, self.status.speed))
            elif not self.status.engine_running:
                self.status.speed = max(0, self.status.speed - 2)
            
            # Simulate GPS coordinates (small random movement)
            self.status.latitude += random.uniform(-0.0001, 0.0001)
            self.status.longitude += random.uniform(-0.0001, 0.0001)
            
            # Notify listeners
            self._notify_status_change()
            time.sleep(0.5)  # Update every 500ms
            
    def _notify_status_change(self):
        """Notify all registered callbacks of status changes"""
        for callback in self.callbacks.values():
            callback(self.status)
            
    def register_callback(self, name: str, callback: Callable):
        """Register a callback for status updates"""
        self.callbacks[name] = callback
        
    def unregister_callback(self, name: str):
        """Unregister a callback"""
        if name in self.callbacks:
            del self.callbacks[name]
            
    def execute_command(self, command: VehicleCommand) -> bool:
        """
        Execute a vehicle command.
        Returns True if successful, False otherwise.
        """
        try:
            if command.command_type == "engine":
                return self._handle_engine_command(command)
            elif command.command_type == "door":
                return self._handle_door_command(command)
            elif command.command_type == "climate":
                return self._handle_climate_command(command)
            elif command.command_type == "gear":
                return self._handle_gear_command(command)
            else:
                return False
        except Exception as e:
            print(f"Error executing command: {e}")
            return False
            
    def _handle_engine_command(self, command: VehicleCommand) -> bool:
        """Handle engine-related commands"""
        if command.action == "start":
            if self.status.battery_level > 10:
                self.status.engine_running = True
                return True
        elif command.action == "stop":
            self.status.engine_running = False
            self.status.speed = 0
            return True
        return False
        
    def _handle_door_command(self, command: VehicleCommand) -> bool:
        """Handle door-related commands"""
        door = command.parameters.get("door", "driver")
        
        if command.action == "open":
            if not self.status.doors_locked and self.status.speed < 5:
                self.status.door_states[door] = True
                return True
        elif command.action == "close":
            self.status.door_states[door] = False
            return True
        elif command.action == "lock_all":
            self.status.doors_locked = True
            return True
        elif command.action == "unlock_all":
            self.status.doors_locked = False
            return True
        return False
        
    def _handle_climate_command(self, command: VehicleCommand) -> bool:
        """Handle climate control commands"""
        if command.action == "set_temperature":
            temp = command.parameters.get("temperature", 22.0)
            if 16 <= temp <= 30:
                self.status.ac_temperature = temp
                return True
        elif command.action == "toggle_ac":
            self.status.ac_running = not self.status.ac_running
            return True
        return False
        
    def _handle_gear_command(self, command: VehicleCommand) -> bool:
        """Handle gear change commands"""
        gear = command.parameters.get("gear", "P")
        if gear in ["P", "R", "N", "D"] and self.status.speed < 5:
            self.status.gear = gear
            return True
        return False
        
    def get_status(self) -> VehicleStatus:
        """Get current vehicle status"""
        return self.status


class CANBusInterface:
    """
    Future implementation for real CAN bus communication
    This would be used in production with actual vehicle hardware
    """
    
    def __init__(self):
        # In production, this would initialize CAN bus connection
        self.connected = False
        
    def connect(self, interface: str = "can0") -> bool:
        """Connect to CAN bus interface"""
        # Implementation for real CAN bus connection
        return False
        
    def send_message(self, can_id: int, data: bytes) -> bool:
        """Send CAN message"""
        # Implementation for sending CAN messages
        return False
        
    def receive_message(self) -> Optional[Dict[str, Any]]:
        """Receive CAN message"""
        # Implementation for receiving CAN messages
        return None
