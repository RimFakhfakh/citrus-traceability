# Hardware Setup

## Edge Devices
The edge layer was implemented using low-power embedded devices acting as local gateways. Each gateway was responsible for:
- Interfacing with environmental sensors
- Timestamping data at the point of acquisition
- Buffering data locally during network outages
- Synchronizing validated data with the blockchain layer

Typical hardware components included:
- Single-board computers (e.g., Raspberry Pi-class devices)
- Local storage (SD card or embedded flash)
- Ethernet or cellular connectivity modules

## Sensors
The pilot deployment used low-cost environmental sensors suitable for agricultural contexts, including:
- Water flow sensors for irrigation monitoring
- Energy consumption meters for storage facilities
- CO₂-related emission estimation derived from fuel or electricity usage
- Temperature and humidity sensors for post-harvest storage monitoring

Sensors were selected based on availability, affordability, and compatibility with open communication protocols.

## Power Supply
Edge devices and sensors were powered using:
- Grid electricity in storage and logistics environments
- Hybrid solutions (grid + battery) in field deployments where needed

Energy-efficient operation was prioritized to support long-term deployments.

## Calibration and Maintenance
Sensors were manually calibrated prior to deployment and periodically verified during the pilot. Although sufficient for short-term validation, automated calibration mechanisms are identified as future improvements.
