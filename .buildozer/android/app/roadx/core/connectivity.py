"""
Wireless Connectivity Simulation
Simulates WiFi, Bluetooth, and cellular connectivity for vehicle
"""

import random
import time
import json
from typing import Dict, Any, Callable, Optional
from threading import Thread, Event
from datetime import datetime

class WirelessSimulator:
    """
    Simulates various wireless connectivity options:
    - WiFi connection to vehicle
    - Bluetooth for short-range communication
    - Cellular/5G for remote connectivity
    - Cloud synchronization
    """
    
    def __init__(self):
        self.wifi_connected = False
        self.bluetooth_connected = False
        self.cellular_connected = True  # Usually always available
        self.signal_strength = 85  # Percentage
        self.data_transmitted = 0  # KB
        self.callbacks: Dict[str, Callable] = {}
        self.is_running = False
        self._thread: Optional[Thread] = None
        self._stop_event = Event()
        
    def start_connectivity_simulation(self):
        """Start simulating connectivity changes"""
        if not self.is_running:
            self.is_running = True
            self._stop_event.clear()
            self._thread = Thread(target=self._simulate_connectivity)
            self._thread.daemon = True
            self._thread.start()
            
    def stop_connectivity_simulation(self):
        """Stop connectivity simulation"""
        self.is_running = False
        if self._thread:
            self._stop_event.set()
            self._thread.join()
            
    def _simulate_connectivity(self):
        """Simulate realistic connectivity changes"""
        while self.is_running and not self._stop_event.is_set():
            # Simulate WiFi connection changes (more volatile)
            if random.random() < 0.1:  # 10% chance to change WiFi status
                self.wifi_connected = not self.wifi_connected
                self._notify_callback('wifi_changed', {
                    'connected': self.wifi_connected,
                    'timestamp': datetime.now()
                })
                
            # Simulate Bluetooth connection (stable when close)
            if random.random() < 0.05:  # 5% chance to change Bluetooth
                self.bluetooth_connected = not self.bluetooth_connected
                self._notify_callback('bluetooth_changed', {
                    'connected': self.bluetooth_connected,
                    'timestamp': datetime.now()
                })
                
            # Simulate signal strength variations
            self.signal_strength += random.randint(-5, 5)
            self.signal_strength = max(0, min(100, self.signal_strength))
            
            # Simulate data transmission
            self.data_transmitted += random.uniform(0.1, 2.0)  # KB per cycle
            
            # Notify listeners of general status
            self._notify_callback('connectivity_update', {
                'wifi': self.wifi_connected,
                'bluetooth': self.bluetooth_connected,
                'cellular': self.cellular_connected,
                'signal_strength': self.signal_strength,
                'data_transmitted': self.data_transmitted
            })
            
            time.sleep(2.0)  # Update every 2 seconds
            
    def _notify_callback(self, event_type: str, data: Dict[str, Any]):
        """Notify registered callbacks"""
        for callback in self.callbacks.values():
            try:
                callback(event_type, data)
            except Exception as e:
                print(f"Callback error: {e}")
                
    def register_callback(self, name: str, callback: Callable):
        """Register callback for connectivity events"""
        self.callbacks[name] = callback
        
    def connect_wifi(self, ssid: str = "VehicleNet") -> bool:
        """Simulate connecting to WiFi"""
        # Simulate connection delay
        time.sleep(1)
        self.wifi_connected = True
        print(f"Connected to WiFi: {ssid}")
        return True
        
    def disconnect_wifi(self) -> bool:
        """Simulate disconnecting from WiFi"""
        self.wifi_connected = False
        print("Disconnected from WiFi")
        return True
        
    def pair_bluetooth(self, device_name: str = "Vehicle-ECU") -> bool:
        """Simulate Bluetooth pairing"""
        # Simulate pairing process
        time.sleep(2)
        self.bluetooth_connected = True
        print(f"Paired with Bluetooth device: {device_name}")
        return True
        
    def send_command(self, command: Dict[str, Any]) -> bool:
        """Simulate sending command over wireless connection"""
        if not any([self.wifi_connected, self.bluetooth_connected, self.cellular_connected]):
            print("No connectivity available!")
            return False
            
        # Simulate network delay
        delay = 0.1 if self.wifi_connected else 0.3 if self.bluetooth_connected else 0.8
        time.sleep(delay)
        
        # Simulate successful transmission
        self.data_transmitted += len(json.dumps(command)) / 1024  # Convert to KB
        print(f"Command sent: {command['action']} via {'WiFi' if self.wifi_connected else 'Bluetooth' if self.bluetooth_connected else 'Cellular'}")
        return True
        
    def get_status(self) -> Dict[str, Any]:
        """Get current connectivity status"""
        return {
            'wifi_connected': self.wifi_connected,
            'bluetooth_connected': self.bluetooth_connected,
            'cellular_connected': self.cellular_connected,
            'signal_strength': self.signal_strength,
            'data_transmitted_kb': round(self.data_transmitted, 2),
            'primary_connection': self._get_primary_connection()
        }
        
    def _get_primary_connection(self) -> str:
        """Determine primary connection type"""
        if self.wifi_connected:
            return "WiFi"
        elif self.bluetooth_connected:
            return "Bluetooth"
        elif self.cellular_connected:
            return "Cellular"
        else:
            return "None"


class SensorSimulator:
    """
    Simulates various automotive sensors:
    - Accelerometer (G-forces)
    - Gyroscope (rotation)
    - GPS (location)
    - Temperature sensors
    - Pressure sensors
    - Proximity sensors
    """
    
    def __init__(self):
        self.is_running = False
        self.callbacks: Dict[str, Callable] = {}
        self._thread: Optional[Thread] = None
        self._stop_event = Event()
        
        # Sensor data
        self.accelerometer = {'x': 0.0, 'y': 0.0, 'z': 9.8}  # m/s²
        self.gyroscope = {'x': 0.0, 'y': 0.0, 'z': 0.0}  # rad/s
        self.gps = {'latitude': 40.7128, 'longitude': -74.0060, 'accuracy': 5.0}  # NYC default
        self.temperature_engine = 90.0  # °C
        self.temperature_ambient = 22.0  # °C
        self.tire_pressure = {'front_left': 32, 'front_right': 32, 'rear_left': 30, 'rear_right': 30}  # PSI
        self.proximity_sensors = {'front': 999, 'rear': 999, 'left': 999, 'right': 999}  # cm
        
    def start_sensor_simulation(self):
        """Start sensor data simulation"""
        if not self.is_running:
            self.is_running = True
            self._stop_event.clear()
            self._thread = Thread(target=self._simulate_sensors)
            self._thread.daemon = True
            self._thread.start()
            
    def stop_sensor_simulation(self):
        """Stop sensor simulation"""
        self.is_running = False
        if self._thread:
            self._stop_event.set()
            self._thread.join()
            
    def _simulate_sensors(self):
        """Simulate realistic sensor data changes"""
        while self.is_running and not self._stop_event.is_set():
            # Simulate accelerometer (vehicle movement)
            self.accelerometer['x'] += random.uniform(-0.5, 0.5)
            self.accelerometer['y'] += random.uniform(-0.5, 0.5)
            self.accelerometer['z'] = 9.8 + random.uniform(-0.2, 0.2)
            
            # Simulate gyroscope (rotation)
            self.gyroscope['x'] += random.uniform(-0.1, 0.1)
            self.gyroscope['y'] += random.uniform(-0.1, 0.1)
            self.gyroscope['z'] += random.uniform(-0.1, 0.1)
            
            # Simulate GPS movement (small random walk)
            self.gps['latitude'] += random.uniform(-0.0001, 0.0001)
            self.gps['longitude'] += random.uniform(-0.0001, 0.0001)
            self.gps['accuracy'] = random.uniform(3.0, 10.0)
            
            # Simulate temperature changes
            self.temperature_engine += random.uniform(-1, 1)
            self.temperature_engine = max(60, min(120, self.temperature_engine))
            
            self.temperature_ambient += random.uniform(-0.5, 0.5)
            self.temperature_ambient = max(-10, min(45, self.temperature_ambient))
            
            # Simulate tire pressure variations
            for tire in self.tire_pressure:
                self.tire_pressure[tire] += random.uniform(-0.1, 0.1)
                self.tire_pressure[tire] = max(20, min(40, self.tire_pressure[tire]))
            
            # Simulate proximity sensors (parking assistance)
            for direction in self.proximity_sensors:
                # Simulate objects nearby occasionally
                if random.random() < 0.1:  # 10% chance of nearby object
                    self.proximity_sensors[direction] = random.uniform(10, 200)
                else:
                    self.proximity_sensors[direction] = 999  # No object detected
                    
            # Notify callbacks with sensor data
            sensor_data = {
                'accelerometer': self.accelerometer.copy(),
                'gyroscope': self.gyroscope.copy(),
                'gps': self.gps.copy(),
                'temperature': {
                    'engine': self.temperature_engine,
                    'ambient': self.temperature_ambient
                },
                'tire_pressure': self.tire_pressure.copy(),
                'proximity': self.proximity_sensors.copy(),
                'timestamp': datetime.now().isoformat()
            }
            
            self._notify_callbacks(sensor_data)
            time.sleep(0.5)  # Update every 500ms
            
    def _notify_callbacks(self, sensor_data: Dict[str, Any]):
        """Notify registered callbacks with sensor data"""
        for callback in self.callbacks.values():
            try:
                callback(sensor_data)
            except Exception as e:
                print(f"Sensor callback error: {e}")
                
    def register_callback(self, name: str, callback: Callable):
        """Register callback for sensor updates"""
        self.callbacks[name] = callback
        
    def get_sensor_data(self) -> Dict[str, Any]:
        """Get current sensor readings"""
        return {
            'accelerometer': self.accelerometer.copy(),
            'gyroscope': self.gyroscope.copy(),
            'gps': self.gps.copy(),
            'temperature_engine': self.temperature_engine,
            'temperature_ambient': self.temperature_ambient,
            'tire_pressure': self.tire_pressure.copy(),
            'proximity': self.proximity_sensors.copy()
        }


class AutoBrakingSystem:
    """
    Simulates automatic emergency braking system
    Uses proximity sensors and speed data to determine when to brake
    """
    
    def __init__(self, vehicle_service):
        self.vehicle_service = vehicle_service
        self.enabled = True
        self.sensitivity = 0.8  # 0.0 to 1.0 (higher = more sensitive)
        self.min_speed_for_braking = 5.0  # km/h
        self.critical_distance = 50.0  # cm
        self.warning_distance = 100.0  # cm
        self.callbacks: Dict[str, Callable] = {}
        
    def process_sensor_data(self, sensor_data: Dict[str, Any]):
        """Process sensor data for auto-braking decisions"""
        if not self.enabled:
            return
            
        # Get current speed from vehicle service
        vehicle_status = self.vehicle_service.get_vehicle_status()
        current_speed = vehicle_status.speed
        
        # Only activate if vehicle is moving
        if current_speed < self.min_speed_for_braking:
            return
            
        # Check proximity sensors
        proximity = sensor_data.get('proximity', {})
        front_distance = proximity.get('front', 999)
        
        # Calculate braking threshold based on speed
        # Higher speed = need more distance
        dynamic_threshold = self.critical_distance + (current_speed * 2)
        
        if front_distance < dynamic_threshold * self.sensitivity:
            # EMERGENCY BRAKING!
            self._trigger_emergency_brake(current_speed, front_distance)
        elif front_distance < self.warning_distance:
            # Warning only
            self._trigger_warning(current_speed, front_distance)
            
    def _trigger_emergency_brake(self, speed: float, distance: float):
        """Trigger emergency braking"""
        print(f"🚨 EMERGENCY BRAKE ACTIVATED! Speed: {speed:.1f} km/h, Distance: {distance:.1f} cm")
        
        # Stop the vehicle through vehicle service
        success = self.vehicle_service.emergency_stop()
        
        # Notify callbacks
        self._notify_callbacks('emergency_brake', {
            'speed': speed,
            'distance': distance,
            'success': success,
            'timestamp': datetime.now()
        })
        
    def _trigger_warning(self, speed: float, distance: float):
        """Trigger collision warning"""
        self._notify_callbacks('collision_warning', {
            'speed': speed,
            'distance': distance,
            'timestamp': datetime.now()
        })
        
    def _notify_callbacks(self, event_type: str, data: Dict[str, Any]):
        """Notify registered callbacks"""
        for callback in self.callbacks.values():
            try:
                callback(event_type, data)
            except Exception as e:
                print(f"Auto-braking callback error: {e}")
                
    def register_callback(self, name: str, callback: Callable):
        """Register callback for auto-braking events"""
        self.callbacks[name] = callback
        
    def set_sensitivity(self, sensitivity: float):
        """Set braking sensitivity (0.0 to 1.0)"""
        self.sensitivity = max(0.0, min(1.0, sensitivity))
        
    def enable(self):
        """Enable auto-braking system"""
        self.enabled = True
        print("✅ Auto-braking system ENABLED")
        
    def disable(self):
        """Disable auto-braking system"""
        self.enabled = False
        print("❌ Auto-braking system DISABLED")
