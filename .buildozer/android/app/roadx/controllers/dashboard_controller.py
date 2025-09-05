"""
Enhanced Dashboard Controller
Manages the main dashboard UI with connectivity and sensor integration
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.clock import Clock
from kivy.properties import ObjectProperty, StringProperty, NumericProperty, BooleanProperty
from roadx.services.vehicle_service import get_vehicle_service
from roadx.models.vehicle import VehicleStatus

class DashboardController(BoxLayout):
    """
    Enhanced dashboard controller with connectivity and sensor features
    """
    
    # Vehicle properties
    current_speed = NumericProperty(0)
    battery_level = NumericProperty(100)
    engine_status = StringProperty("OFF")
    gear_position = StringProperty("P")
    doors_locked = BooleanProperty(True)
    ac_temperature = NumericProperty(22)
    ac_running = BooleanProperty(False)
    
    # Connectivity properties
    wifi_connected = BooleanProperty(False)
    bluetooth_connected = BooleanProperty(False)
    signal_strength = NumericProperty(85)
    connection_type = StringProperty("Cellular")
    
    # Sensor properties
    engine_temp = NumericProperty(90)
    ambient_temp = NumericProperty(22)
    front_distance = NumericProperty(999)
    gps_accuracy = NumericProperty(5.0)
    
    # Auto-braking properties
    auto_brake_enabled = BooleanProperty(True)
    collision_warning = BooleanProperty(False)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Get the enhanced vehicle service
        self.vehicle_service = get_vehicle_service()
        
        # Register for vehicle status updates
        self.vehicle_service.register_status_callback("dashboard", self._on_vehicle_status_update)
        
        # Schedule periodic UI updates
        Clock.schedule_interval(self._update_ui, 0.5)
        
        # Schedule connectivity updates
        Clock.schedule_interval(self._update_connectivity, 2.0)
        
        # Schedule sensor updates
        Clock.schedule_interval(self._update_sensors, 1.0)
        
    def _on_vehicle_status_update(self, status: VehicleStatus):
        """Handle vehicle status updates from the service"""
        Clock.schedule_once(lambda dt: self._update_properties(status), 0)
        
    def _update_properties(self, status: VehicleStatus):
        """Update UI properties with new status data"""
        self.current_speed = round(status.speed, 1)
        self.battery_level = round(status.battery_level, 1)
        self.engine_status = "ON" if status.engine_running else "OFF"
        self.gear_position = status.gear
        self.doors_locked = status.doors_locked
        self.ac_temperature = status.ac_temperature
        self.ac_running = status.ac_running
        
    def _update_ui(self, dt):
        """Periodic UI update method"""
        status = self.vehicle_service.get_vehicle_status()
        self._update_properties(status)
        
    def _update_connectivity(self, dt):
        """Update connectivity status"""
        try:
            conn_status = self.vehicle_service.get_connectivity_status()
            self.wifi_connected = conn_status.get('wifi_connected', False)
            self.bluetooth_connected = conn_status.get('bluetooth_connected', False)
            self.signal_strength = conn_status.get('signal_strength', 0)
            self.connection_type = conn_status.get('primary_connection', 'None')
        except Exception as e:
            print(f"Connectivity update error: {e}")
            
    def _update_sensors(self, dt):
        """Update sensor data"""
        try:
            sensor_data = self.vehicle_service.get_sensor_data()
            self.engine_temp = round(sensor_data.get('temperature_engine', 90), 1)
            self.ambient_temp = round(sensor_data.get('temperature_ambient', 22), 1)
            
            proximity = sensor_data.get('proximity', {})
            self.front_distance = round(proximity.get('front', 999), 1)
            
            gps = sensor_data.get('gps', {})
            self.gps_accuracy = round(gps.get('accuracy', 5.0), 1)
            
            # Update collision warning based on proximity
            self.collision_warning = self.front_distance < 100 and self.current_speed > 10
            
        except Exception as e:
            print(f"Sensor update error: {e}")
            
    def format_time(self):
        """Format current time for display"""
        from datetime import datetime
        return datetime.now().strftime("%H:%M:%S")
        
    # Connectivity Control Methods
    def on_connect_wifi(self):
        """Handle WiFi connection"""
        self.vehicle_service.connect_wifi("VehicleNet")
        
    def on_pair_bluetooth(self):
        """Handle Bluetooth pairing"""
        self.vehicle_service.pair_bluetooth("Vehicle-ECU")
        
    # Auto-braking Control Methods
    def on_toggle_auto_braking(self):
        """Toggle auto-braking system"""
        if self.auto_brake_enabled:
            self.vehicle_service.disable_auto_braking()
        else:
            self.vehicle_service.enable_auto_braking()
        self.auto_brake_enabled = not self.auto_brake_enabled
        
    def on_set_brake_sensitivity(self, sensitivity):
        """Set auto-braking sensitivity"""
        self.vehicle_service.set_auto_braking_sensitivity(sensitivity)
        
    # Enhanced Engine Control Methods (now with wireless support)
    def on_start_engine(self):
        """Handle start engine button press with connectivity"""
        self.vehicle_service.start_engine()
        
    def on_stop_engine(self):
        """Handle stop engine button press"""
        self.vehicle_service.stop_engine()
        
    # Door Control Methods
    def on_toggle_door_locks(self):
        """Handle door lock toggle"""
        if self.doors_locked:
            self.vehicle_service.unlock_all_doors()
        else:
            self.vehicle_service.lock_all_doors()
            
    def on_open_door(self, door_name):
        """Handle individual door open"""
        self.vehicle_service.open_door(door_name)
        
    def on_close_door(self, door_name):
        """Handle individual door close"""
        self.vehicle_service.close_door(door_name)
        
    # Climate Control Methods
    def on_temperature_change(self, new_temp):
        """Handle temperature change"""
        self.vehicle_service.set_temperature(new_temp)
        
    def on_toggle_ac(self):
        """Handle AC toggle"""
        self.vehicle_service.toggle_ac()
        
    # Transmission Control Methods
    def on_gear_change(self, gear):
        """Handle gear change"""
        self.vehicle_service.change_gear(gear)
        
    # Safety Methods
    def on_emergency_stop(self):
        """Handle emergency stop button"""
        self.vehicle_service.emergency_stop()
        
    def on_destroy(self):
        """Cleanup when controller is destroyed"""
        self.vehicle_service.unregister_status_callback("dashboard")


# Keep backward compatibility with old Dashboard class
Dashboard = DashboardController
