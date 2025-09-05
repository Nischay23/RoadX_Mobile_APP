"""
Test suite for RoadX application
Run with: python -m pytest tests/
"""

import unittest
import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from roadx.services.vehicle_service import VehicleService
from roadx.models.vehicle import VehicleStatus, VehicleCommand
from roadx.core.hardware import VehicleSimulator

class TestVehicleService(unittest.TestCase):
    """Test the vehicle service functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.service = VehicleService()
        
    def tearDown(self):
        """Clean up after tests"""
        self.service.shutdown()
        
    def test_engine_control(self):
        """Test engine start/stop functionality"""
        # Test engine start
        result = self.service.start_engine()
        self.assertTrue(result)
        
        status = self.service.get_vehicle_status()
        self.assertTrue(status.engine_running)
        
        # Test engine stop
        result = self.service.stop_engine()
        self.assertTrue(result)
        
        status = self.service.get_vehicle_status()
        self.assertFalse(status.engine_running)
        
    def test_door_control(self):
        """Test door lock/unlock functionality"""
        # Test unlock
        result = self.service.unlock_all_doors()
        self.assertTrue(result)
        
        status = self.service.get_vehicle_status()
        self.assertFalse(status.doors_locked)
        
        # Test lock
        result = self.service.lock_all_doors()
        self.assertTrue(result)
        
        status = self.service.get_vehicle_status()
        self.assertTrue(status.doors_locked)
        
    def test_climate_control(self):
        """Test climate control functionality"""
        # Test temperature setting
        result = self.service.set_temperature(25.0)
        self.assertTrue(result)
        
        status = self.service.get_vehicle_status()
        self.assertEqual(status.ac_temperature, 25.0)
        
        # Test invalid temperature
        result = self.service.set_temperature(50.0)  # Too high
        self.assertFalse(result)

class TestVehicleModels(unittest.TestCase):
    """Test vehicle data models"""
    
    def test_vehicle_status_serialization(self):
        """Test VehicleStatus to/from dict conversion"""
        status = VehicleStatus()
        status.speed = 50.0
        status.battery_level = 80.0
        
        # Test to_dict
        data = status.to_dict()
        self.assertEqual(data['speed'], 50.0)
        self.assertEqual(data['battery_level'], 80.0)
        
        # Test from_dict
        new_status = VehicleStatus.from_dict(data)
        self.assertEqual(new_status.speed, 50.0)
        self.assertEqual(new_status.battery_level, 80.0)
        
    def test_vehicle_command(self):
        """Test VehicleCommand creation"""
        command = VehicleCommand(
            command_type="door",
            action="open",
            parameters={"door": "driver"}
        )
        
        self.assertEqual(command.command_type, "door")
        self.assertEqual(command.action, "open")
        self.assertEqual(command.parameters["door"], "driver")

if __name__ == '__main__':
    unittest.main()
