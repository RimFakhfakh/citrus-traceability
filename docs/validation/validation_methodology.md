# Validation Methodology

## Validation Objectives
The validation methodology aims to assess:
- Reliability of environmental data acquisition
- Consistency of data transmission and buffering mechanisms
- Integrity of data recorded on the blockchain
- Coherence between on-chain records and off-chain sensor data

## Data Flow Validation
Validation was conducted along the complete data pipeline:
1. Sensor-level data acquisition and timestamping
2. Edge-layer preprocessing, filtering, and buffering
3. Secure data synchronization with the blockchain layer
4. Retrieval and visualization through the user interface

At each stage, data completeness, temporal ordering, and integrity were verified.

## Consistency Checks
The following checks were applied:
- Comparison between raw sensor logs and blockchain-anchored hashes
- Verification of chronological consistency between acquisition timestamps and blockchain transaction timestamps
- Detection of missing, duplicated, or out-of-order records

## Network Resilience Validation
Connectivity interruptions were intentionally observed during the pilot:
- Data continued to be collected locally at the edge
- Buffered data were synchronized once connectivity was restored
- No data loss or timestamp inconsistencies were observed

This confirms the effectiveness of the edge buffering strategy under realistic network constraints.

## Validation Scope and Limitations
The validation focuses on functional correctness and system robustness rather than statistical performance benchmarking. Quantitative stress testing and large-scale throughput evaluation are identified as future work.
