# RoadX - EV Automobile Control System

A scalable Kivy-based mobile application for controlling electric vehicles, designed for automobile integration.

## 🚗 Features

### Current Features

- **Real-time Vehicle Dashboard**: Speed, battery level, engine status
- **Engine Control**: Start/stop engine with safety checks
- **Door Control**: Individual door control and central locking
- **Gear Management**: P, R, N, D gear selection
- **Climate Control**: AC temperature control
- **Emergency Stop**: Safety emergency stop function

### Planned Features

- **GPS Navigation**: Real-time location tracking
- **Remote Diagnostics**: Vehicle health monitoring
- **Voice Control**: Hands-free operation
- **Charging Management**: Smart charging features
- **Security System**: Anti-theft and monitoring

## 🏗️ Architecture

### Project Structure

```
roadx_app/
├── main.py                     # Application entry point
├── buildozer.spec             # Android build configuration
├── roadx/                     # Main package
│   ├── core/                  # Core hardware abstraction
│   │   └── hardware.py        # Vehicle simulation & CAN bus interface
│   ├── services/              # Business logic layer
│   │   └── vehicle_service.py # Main vehicle service
│   ├── controllers/           # UI controllers
│   │   └── dashboard_controller.py
│   ├── models/                # Data models
│   │   └── vehicle.py         # Vehicle status and commands
│   ├── ui/                    # User interface files
│   │   ├── dashboard.kv       # Original dashboard UI
│   │   └── enhanced_dashboard.kv # Enhanced UI
│   └── utils/                 # Utility functions
│       └── helpers.py
├── assets/                    # App resources
│   ├── icons/                 # App icons
│   └── sounds/                # Sound files
├── tests/                     # Test suite
│   └── test_roadx.py
└── docs/                      # Documentation
```

### Architecture Patterns

- **MVC (Model-View-Controller)**: Clean separation of concerns
- **Service Layer**: Business logic abstraction
- **Hardware Abstraction Layer**: Easy hardware simulation/integration
- **Observer Pattern**: Real-time status updates

## 🛠️ Technology Stack

- **Frontend**: Kivy (Python GUI framework)
- **Backend**: Python 3.11
- **Mobile**: Android (via Buildozer)
- **Hardware Simulation**: Custom Python simulator
- **Future Integration**: CAN bus, OBD-II protocols

## 🚀 Getting Started

### Prerequisites

```bash
# Python 3.11+
python3 --version

# Virtual environment
python3 -m venv kivy311-env
source kivy311-env/bin/activate  # Linux/Mac
# or
kivy311-env\Scripts\activate     # Windows
```

### Installation

```bash
# Install dependencies
pip install kivy buildozer

# For hardware integration (future)
pip install python-can pyserial
```

### Running the App

```bash
# Desktop development
python main.py

# Build Android APK
buildozer android debug
```

## 🔧 Development

### Hardware Simulation

The app includes a sophisticated vehicle simulator that mimics real ECU behavior:

- Battery management with charging simulation
- Realistic speed changes based on gear and engine status
- Door lock/unlock mechanisms with safety checks
- Temperature control with bounds checking

### Testing

```bash
# Run tests
python -m pytest tests/
```

## 📱 Mobile Integration

### Android Build

The app is configured for Android deployment with:

- ARM64 and ARMv7 architecture support
- Proper permissions for vehicle integration
- Optimized for automotive displays

### Future Hardware Integration

- **CAN Bus Interface**: Direct ECU communication
- **OBD-II Port**: Standard vehicle diagnostics
- **Bluetooth/WiFi**: Wireless vehicle connection
- **NFC**: Keyless entry integration

## 🛡️ Safety Features

- Engine start requires sufficient battery level
- Door operations blocked at high speeds
- Emergency stop functionality
- Parameter validation for all commands
- Real-time safety status monitoring

## 📈 Roadmap

### Phase 1: Core Features (Current)

- ✅ Basic dashboard and controls
- ✅ Vehicle simulation
- ✅ Android deployment

### Phase 2: Enhanced Features

- 🔄 GPS integration
- 🔄 Voice control
- 🔄 Push notifications
- 🔄 User profiles

### Phase 3: Hardware Integration

- 🔄 Real CAN bus communication
- 🔄 OBD-II diagnostics
- 🔄 IoT connectivity
- 🔄 Cloud synchronization

### Phase 4: Advanced Features

- 🔄 AI-powered diagnostics
- 🔄 Predictive maintenance
- 🔄 Fleet management
- 🔄 Autonomous features

## 👥 Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new features
4. Ensure all tests pass
5. Submit a pull request

## 📄 License

This project is part of an internship program for automobile integration development.

## 🆘 Support

For support and questions, please contact the development team or create an issue in the repository.
