"""
RoadX Mobile App - EV Automobile Control System
Main application entry point
"""

from kivy.app import App
from kivy.lang import Builder
from kivy.config import Config
import os

# Configure Kivy settings
Config.set('graphics', 'width', '400')
Config.set('graphics', 'height', '600')

# Import after Config
from roadx.controllers.dashboard_controller import DashboardController
from roadx.services.vehicle_service import get_vehicle_service
from roadx.utils.helpers import load_settings

# Load the enhanced KV file
kv_file_path = os.path.join(os.path.dirname(__file__), 'roadx', 'ui', 'enhanced_dashboard.kv')
if os.path.exists(kv_file_path):
    Builder.load_file(kv_file_path)
else:
    # Fallback to old KV file
    Builder.load_file('roadx/ui/dashboard.kv')

class RoadXApp(App):
    """Main RoadX Application"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.settings = load_settings()
        
    def build(self):
        """Build the main application widget"""
        # Initialize services
        self.vehicle_service = get_vehicle_service()
        
        # Return the main dashboard controller
        return DashboardController()
        
    def on_stop(self):
        """Called when app is closing"""
        # Cleanup services
        if hasattr(self, 'vehicle_service'):
            self.vehicle_service.shutdown()

if __name__ == '__main__':
    RoadXApp().run()