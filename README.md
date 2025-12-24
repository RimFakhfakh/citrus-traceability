# Agro-Traceability IoT–Blockchain Platform

This repository provides the reference implementation and experimental artifacts supporting the pilot deployment described in the associated journal paper:

**“A Blockchain-Enabled IoT Architecture for Environmental Traceability and Sustainability Assessment in Citrus Supply Chains”**

The project aims to demonstrate the **technical feasibility**, **functional scalability**, and **practical usability** of an IoT- and blockchain-based platform for monitoring, tracing, and communicating environmental sustainability indicators (water consumption, energy usage, and CO₂ emissions) in agricultural supply chains.

---

## 1. Project Overview

The proposed system integrates:
- **IoT sensing** for real-time environmental data acquisition,
- **Edge computing** for local preprocessing, buffering, and timestamping,
- **Permissioned blockchain** for secure, immutable traceability of environmental data,
- **User-facing interfaces** for visualization and decision support across multiple stakeholder roles.

The platform was validated through a **real-world pilot deployment** conducted over a four-week period on multiple citrus farms and associated logistics operations in Tunisia.  
The primary objective of this deployment was to validate system functionality and operational feasibility rather than to produce statistically representative environmental benchmarks.

---

## 2. Repository Structure

This repository is organized as follows:
agro-traceability-iot-blockchain/
├── docs/ # Architecture, workflow, deployment, and validation documentation
├── smart-contracts/ # Solidity smart contracts for traceability and access control
├── edge-layer/ # IoT data acquisition, buffering, preprocessing, and timestamping
├── backend/ # API services and blockchain integration logic
├── frontend/ # Dashboard descriptions and user interface specifications
├── datasets/ # Anonymized sample data and representative logs
├── experiments/ # Pilot results summaries and experimental artifacts
├── scripts/ # Deployment and simulation scripts
└── README.md


Each folder contains a dedicated `README.md` describing its role and contents.

---

## 3. Evidence of Real-Time Data Collection

The system was designed to support **continuous, real-time environmental monitoring** under rural connectivity constraints.

- All IoT sensor measurements are **timestamped at the acquisition level**.
- Data are **locally buffered and logged at edge gateways** prior to transmission.
- Each data packet includes a sensor ID, acquisition timestamp, batch reference, and supply-chain stage.
- Processed data are submitted to the blockchain layer, where **transaction timestamps and cryptographic hashes** provide verifiable evidence of real-time ingestion and ordering.

Due to confidentiality agreements with participating farms, **raw sensor logs cannot be publicly released**.  
However, this repository provides:
- **Anonymized and representative log samples** (`datasets/anonymized_logs/`)
- **Sample environmental datasets** reflecting real sampling rates and data structures
- **Detailed documentation of logging mechanisms and validation procedures**

These materials enable independent assessment of the system’s real-time data handling capabilities.

---

## 4. Smart Contracts and Blockchain Layer

The `smart-contracts/` directory contains reference Solidity contracts implementing:
- Environmental data registration linked to product batches,
- Immutable timestamping and hashing of sustainability indicators,
- Role-based access control for producers, distributors, and auditors.

The blockchain design follows a **permissioned architecture** using energy-efficient consensus mechanisms, avoiding energy-intensive mining while preserving data integrity and traceability.

---

## 5. Edge Computing and Connectivity Management

The `edge-layer/` directory implements:
- Sensor data acquisition and local buffering,
- Noise filtering, aggregation, and timestamping,
- Intermittent connectivity handling through store-and-forward mechanisms.

These components address common rural challenges such as unstable internet connectivity and limited bandwidth, ensuring that no data is lost during network outages.

---

## 6. Validation and Accuracy Assessment

Sensor calibration and validation protocols are documented in `docs/validation/`.

During the pilot deployment:
- Sensor readings were compared against certified reference instruments,
- A total of 45 paired ground-truth measurements were collected,
- Accuracy exceeded 95% for water and energy metrics under a ±5% deviation threshold.

Carbon footprint estimates were validated against IPCC-based emission factor ranges for comparable citrus production systems.

---

## 7. Data Availability and Reproducibility

Due to ethical and confidentiality constraints:
- Full raw datasets and operational logs cannot be released.
- Farm identities and precise geolocations are anonymized.

To support reproducibility, this repository includes:
- Representative sample datasets,
- Data schemas and sampling configurations,
- Validation methodologies and performance metrics,
- Simulation scripts to reproduce data flows.

---

## 8. Intended Audience

This repository is intended for:
- Researchers working on IoT-, blockchain-, and sustainability-driven agri-food systems,
- Developers interested in environmental traceability platforms,
- Reviewers and practitioners seeking evidence of real-world implementation feasibility.

---



