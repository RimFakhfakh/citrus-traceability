# Network Constraints and Connectivity Conditions

## Connectivity Environment
The pilot deployment was conducted in rural agricultural areas where network connectivity is variable and often unreliable. Observed conditions included:
- Intermittent cellular coverage
- Variable bandwidth availability
- Temporary network outages during field operations

These constraints reflect realistic conditions faced by many smallholder and medium-scale farms.

## Mitigation Strategies
To address connectivity challenges, the system relies on:
- Local buffering of sensor data at the edge layer
- Persistent logging of timestamped measurements
- Deferred synchronization with the blockchain layer when connectivity is restored

This approach ensures no data loss and preserves the temporal ordering of measurements.

## Synchronization Behavior
During network disruptions:
- Data continued to be collected and stored locally
- Blockchain submission was temporarily suspended
- Upon reconnection, buffered data were transmitted in chronological order

Blockchain transaction timestamps and cryptographic hashes provide verifiable evidence of delayed but consistent data ingestion.

## Implications for Scalability
While the pilot confirmed robustness under intermittent connectivity, large-scale deployments may require:
- Redundant communication channels
- Adaptive transmission scheduling
- Advanced synchronization and compression mechanisms

These aspects are identified as directions for future work.
