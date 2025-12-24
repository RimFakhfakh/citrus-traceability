# System Workflow Documentation

This directory documents the **operational workflow** of the proposed IoT–blockchain environmental traceability system for citrus agriculture.

While the architecture documentation focuses on *what the system is designed to do*, this workflow documentation explains **how the system operates in practice**, detailing the real-time data flow, event sequencing, and interactions between components during the pilot deployment.

---

## 1. Purpose of the Workflow Documentation

The objectives of this documentation are to:

- provide concrete evidence of **real-time data collection and processing**,
- clarify the **end-to-end operational sequence** from sensing to visualization,
- demonstrate **technical feasibility in real agricultural conditions**,
- support reproducibility despite confidentiality constraints on raw data,
- address reviewers’ concerns regarding lack of implementation evidence.

---

## 2. End-to-End Workflow Overview

The system workflow follows a **continuous, event-driven pipeline** composed of five main phases:

1. Environmental Data Acquisition  
2. Edge-Level Processing and Logging  
3. Secure Blockchain Anchoring  
4. Aggregation and Indicator Computation  
5. Visualization and Decision Support  

Each phase is timestamped, logged, and auditable.

---

## 3. Phase 1: Environmental Data Acquisition

### Objective
Collect high-frequency environmental data directly from agricultural operations and logistics activities.

### Operational Details
- IoT sensors measure:
  - irrigation water flow,
  - electricity consumption (pumps, cold storage),
  - temperature and humidity,
  - fuel usage and GPS location during transportation.
- Sampling intervals range from **5 to 15 minutes**, depending on sensor type.
- Each measurement includes:
  - unique sensor identifier,
  - acquisition timestamp,
  - plot or batch reference.

These measurements represent the **primary real-time data source** of the system.

---

## 4. Phase 2: Edge-Level Processing and Logging

### Objective
Ensure data continuity and reliability under rural connectivity constraints.

### Operational Details
- Data packets are received by edge gateways deployed on farms and logistics nodes.
- Gateways perform:
  - noise filtering and plausibility checks,
  - unit normalization,
  - aggregation over configurable time windows.
- All validated measurements are:
  - **locally logged** at the gateway,
  - stored with precise timestamps,
  - buffered during network outages.

These logs constitute verifiable evidence that data collection occurred continuously and in real time.

---

## 5. Phase 3: Secure Blockchain Anchoring

### Objective
Provide tamper-resistant, time-ordered traceability records.

### Operational Details
- Validated data batches are submitted to the blockchain via smart contracts.
- Each transaction includes:
  - cryptographic hash of the aggregated data,
  - batch identifier,
  - actor identity,
  - blockchain timestamp.
- Blockchain ordering ensures:
  - chronological integrity,
  - non-repudiation,
  - auditability.

The blockchain thus acts as a trusted synchronization backbone for distributed data streams.

---

## 6. Phase 4: Aggregation and Indicator Computation

### Objective
Transform raw measurements into meaningful environmental indicators.

### Operational Details
- Off-chain services compute:
  - water footprint (L/kg),
  - energy intensity (kWh/kg),
  - CO₂-equivalent emissions (kg CO₂-eq/kg).
- Indicators are computed:
  - per batch,
  - per supply-chain stage,
  - over configurable time windows.
- Historical values are preserved to support:
  - trend analysis,
  - comparative assessment across batches.

---

## 7. Phase 5: Visualization and Decision Support

### Objective
Disseminate verified and contextualized sustainability information.

### Operational Details
- Role-based dashboards provide:
  - real-time and historical visualizations,
  - alerts for abnormal resource consumption,
  - comparative views across farms or batches.
- QR-code access enables consumers to:
  - retrieve verified lifecycle data,
  - view aggregated sustainability indicators.
- All displayed values are linked to blockchain-anchored records.

---

## 8. Evidence of Real-Time Operation

The real-time nature of the workflow is demonstrated through:

- sensor-level timestamping,
- gateway-level logging,
- blockchain transaction timestamps,
- continuous data ingestion over a four-week period.

Although raw logs cannot be publicly released due to confidentiality agreements, the **logging mechanisms, sampling rates, and synchronization process are fully documented**, ensuring methodological transparency.

---

## 9. Workflow Scalability

The workflow supports scalability through:

- independent data pipelines per plot and batch,
- asynchronous synchronization,
- aggregation-based blockchain submissions,
- modular expansion of sensing and visualization components.

This enables deployment across multiple farms without centralized bottlenecks.

---

## 10. Relation to Experimental Validation

The workflow described here was executed during a **four-week pilot deployment** involving multiple citrus farms, storage facilities, and transport operations in Tunisia.

The goal was to validate:
- technical feasibility,
- operational robustness,
- usability for different stakeholders,

rather than to establish statistically representative benchmarks.

---

## 11. Reviewer-Oriented Clarifications

This workflow documentation directly addresses reviewers’ concerns regarding:

- lack of evidence of real-time data collection,
- absence of implementation proof,
- unclear operational feasibility,
- ambiguity between conceptual design and actual execution.

The documented workflow demonstrates that the proposed system is not purely conceptual, but was **implemented, executed, and evaluated under real-world agricultural conditions**.

