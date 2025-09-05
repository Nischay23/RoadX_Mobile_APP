from kivy.uix.boxlayout import BoxLayout
from kivy.clock import Clock
from kivy.properties import ObjectProperty
import random

class Dashboard(BoxLayout):
    # These properties link to the widgets with matching IDs in the .kv file
    speed_label = ObjectProperty(None)
    battery_label = ObjectProperty(None)
    status_label = ObjectProperty(None)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Start the data simulation when the dashboard is created
        Clock.schedule_interval(self.update_data, 1.0)

    def update_data(self, dt):
        """This function is our temporary sensor simulator."""
        current_speed = random.randint(0, 120)
        current_battery = random.randint(0, 100)

        # Update the text of the labels via their IDs
        self.ids.speed_label.text = f'Speed: {current_speed} km/h'
        self.ids.battery_label.text = f'Battery: {current_battery}%'

        # This is the control logic your ECE friend would design
        if current_speed > 80:
            self.ids.status_label.text = 'Status: WARNING! High Speed!'
            self.ids.status_label.color = (1, 0, 0, 1)  # Red
        else:
            self.ids.status_label.text = 'Status: All Systems Normal'
            self.ids.status_label.color = (0, 1, 0, 1)  # Green