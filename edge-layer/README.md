# Edge Layer – Real-Time Data Acquisition and Processing

This directory contains the components responsible for **edge-level data acquisition, preprocessing, buffering, and synchronization** in the proposed IoT–blockchain traceability architecture.

The edge layer plays a **critical role in ensuring system feasibility in rural agricultural environments**, where connectivity is intermittent and computational resources are constrained. It acts as an intermediary between IoT sensors and the blockchain infrastructure.

---

## 1. Role of the Edge Layer in the System Architecture

As described in Section 3 (System Architecture) and the System Workflow, the edge layer is designed to:

- enable **real-time environmental data collection**,
- mitigate unreliable internet connectivity,
- reduce latency and bandwidth usage,
- ensure data integrity before blockchain submission,
- provide verifiable evidence of continuous monitoring.

The edge layer operates **independently of permanent network availability**, which is essential for rural citrus farms.

---

## 2. Directory Structure

edge-layer/
├── data-acquisition/
│ ├── sensor_reader.py
│ ├── gateway_listener.py
│ └── timestamping_module.py
│
├── preprocessing/
│ ├── filtering.py
│ ├── aggregation.py
│ └── validation.py
│
├── buffering/
│ ├── local_cache.db
│ └── sync_manager.py
│
├── blockchain-interface/
│ ├── hash_generator.py
│ └── contract_client.py
│
├── logs/
│ ├── acquisition_logs/
│ ├── transmission_logs/
│ └── error_logs/
│
└── README.md


---

## 3. Real-Time Data Acquisition

### 3.1 Sensor Integration
Edge gateways collect data from heterogeneous IoT devices, including:
- irrigation water flow meters,
- electricity smart meters,
- temperature and humidity sensors,
- vehicle-mounted telematics units.

Each sensor reading is:
- timestamped at acquisition,
- tagged with a unique sensor ID,
- linked to a batch and operational stage.

Sampling intervals range from **5 to 15 minutes**, depending on sensor type.

---

### 3.2 Timestamping and Logging

Every acquired measurement is logged locally before transmission.

Each log entry contains:
- sensor identifier,
- acquisition timestamp,
- measured value,
- gateway identifier,
- batch reference.

These logs provide **verifiable evidence of real-time data collection**, independent of blockchain availability.

---

## 4. Preprocessing and Validation

Before any data leaves the farm site, the edge layer performs:

- noise filtering,
- range validation (plausibility checks),
- aggregation over configurable time windows,
- detection of missing or anomalous values.

This reduces:
- unnecessary data transmission,
- blockchain transaction volume,
- propagation of faulty measurements.

---

## 5. Connectivity Management and Buffering

### 5.1 Local Buffering
Due to intermittent rural connectivity, all validated data are stored in a **local buffer** (lightweight embedded database).

Data remain locally cached until:
- a stable connection is available,
- synchronization conditions are met.

---

### 5.2 Synchronization Strategy
The synchronization manager:
- batches data for efficient transmission,
- retries failed transmissions,
- preserves chronological ordering.

This guarantees **eventual consistency** between edge nodes and the blockchain ledger.

---

## 6. Blockchain Interface

Before submission to the blockchain:
1. aggregated data are hashed (SHA-256),
2. metadata are prepared (timestamp, batch ID, stage),
3. smart contract calls are generated.

Only **cryptographic hashes and metadata** are transmitted to the blockchain, while raw sensor logs remain off-chain.

This design ensures:
- scalability,
- privacy preservation,
- low blockchain overhead.

---

## 7. Evidence of Implementation and Real-World Deployment

The edge layer was **actively deployed during a four-week pilot study** involving:
- three citrus farms,
- irrigation, storage, and transportation stages,
- real-time environmental monitoring.

Operational evidence includes:
- continuous acquisition logs,
- timestamped synchronization records,
- successful blockchain anchoring of data hashes.

Due to confidentiality agreements, raw logs are not publicly released. However:
- logging mechanisms,
- sampling rates,
- validation procedures,
- synchronization workflows  
are fully documented to ensure reproducibility.

---

## 8. Scalability Considerations

The edge layer supports horizontal scalability through:
- addition of new sensors without architectural changes,
- deployment of multiple gateways per farm,
- independent operation of gateways across farms.

Edge-based preprocessing prevents performance degradation when scaling sensor density or monitored sites.

---

## 9. Limitations and Future Extensions

Current edge functionality focuses on:
- data acquisition,
- validation,
- buffering,
- secure synchronization.

Future extensions may include:
- AI-based anomaly detection at the edge,
- predictive irrigation scheduling,
- adaptive sampling strategies based on environmental context.

These extensions are intentionally kept off-chain to preserve efficiency and flexibility.

---

## 10. Relevance for Reviewers’ Concerns

This edge layer directly addresses:
- lack of constant internet connectivity in rural areas,
- need for real-time data collection evidence,
- scalability across farms and sensors,
- computational constraints of agricultural environments.

It constitutes a **core technical proof** of the system’s feasibility beyond a purely conceptual framework.
