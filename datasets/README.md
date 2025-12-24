# Datasets and Experimental Data Artifacts

This directory contains **representative datasets and anonymized data artifacts** supporting the experimental validation of the proposed IoT–blockchain traceability platform described in the associated journal paper.

The datasets provided here are intended to demonstrate:
- the **structure and format** of real-time environmental data streams,
- the **logging and timestamping mechanisms** used during the pilot deployment,
- the **methodological soundness** of the validation procedures,
- the **reproducibility** of the experimental workflow.

---

## 1. Data Availability Statement

Due to **confidentiality agreements** with participating citrus farms and logistics operators, **raw sensor logs and full operational datasets cannot be publicly released**.

Specifically:
- Farm identities and exact geolocations are protected,
- Continuous raw sensor streams contain commercially sensitive information,
- Blockchain transaction records are linked to private permissioned nodes.

To balance transparency and ethical constraints, this repository provides **anonymized and representative datasets** that accurately reflect:
- real sampling rates,
- data schemas,
- timestamping logic,
- batch-level aggregation mechanisms,
- validation methodologies.

---

## 2. Directory Structure

datasets/
├── anonymized_logs/
│ ├── edge_gateway_log_sample.csv
│ ├── sensor_stream_sample.csv
│ └── blockchain_tx_sample.json
│
├── aggregated_indicators/
│ ├── batch_environmental_metrics.csv
│ └── farm_level_summary.csv
│
├── validation_samples/
│ ├── ground_truth_measurements.csv
│ └── sensor_vs_reference_comparison.csv
│
└── schemas/
├── sensor_data_schema.json
├── blockchain_record_schema.json
└── batch_metadata_schema.json


---

## 3. Description of Provided Data

### 3.1 Anonymized Logs (`anonymized_logs/`)

This folder contains **sample log files** extracted from the pilot deployment and anonymized for public release.

- **`edge_gateway_log_sample.csv`**  
  Demonstrates edge-level logging with:
  - sensor ID,
  - acquisition timestamp,
  - preprocessing timestamp,
  - batch reference,
  - supply-chain stage.

- **`sensor_stream_sample.csv`**  
  Illustrates real-time sensor data streams with sampling intervals ranging from 5 to 15 minutes, consistent with the pilot configuration.

- **`blockchain_tx_sample.json`**  
  Contains representative blockchain transaction records, including:
  - hashed environmental data,
  - smart contract function calls,
  - transaction timestamps,
  - block identifiers.

These logs provide **verifiable evidence of real-time data acquisition and ordering**, even though full logs remain confidential.

---

### 3.2 Aggregated Environmental Indicators (`aggregated_indicators/`)

This folder includes **batch-level and farm-level environmental metrics** derived from sensor data:

- Water consumption (L/kg),
- Electricity usage (kWh/kg),
- CO₂ emissions (kg CO₂-eq/kg),
- Composite eco-scores used for comparative visualization.

These datasets correspond to the indicators reported in the *Results and Discussion* section of the paper.

---

### 3.3 Validation Samples (`validation_samples/`)

To support claims regarding data accuracy, this folder provides **representative validation datasets**, including:

- Ground-truth measurements collected using certified reference instruments,
- Paired comparisons between sensor readings and reference values,
- Deviation-based accuracy metrics.

These samples reflect the validation protocol applied during the four-week pilot deployment, where sensor accuracy exceeded 95% under a ±5% deviation threshold.

---

### 3.4 Data Schemas (`schemas/`)

JSON schemas defining:
- sensor data formats,
- blockchain record structures,
- batch metadata models.

These schemas enable other researchers to **replicate the data pipeline** or simulate compatible datasets.

---

## 4. Real-Time Data Collection Evidence

Although continuous raw streams are not publicly available, the datasets provided here demonstrate:

- acquisition-level timestamping,
- edge-level buffering and logging,
- blockchain-level timestamp synchronization,
- immutable registration of environmental records.

Together with the workflow and architecture documentation, these artifacts substantiate the claim that **real-time data collection was effectively implemented and operational during the pilot deployment**.

---

## 5. Intended Use

These datasets are provided for:
- methodological inspection by reviewers,
- replication of data processing pipelines,
- simulation and benchmarking of similar traceability systems,
- educational and research purposes.

They are **not intended to serve as statistically representative benchmarks** for citrus production performance.

---

## 6. Reproducibility and Extensions

Researchers wishing to reproduce or extend the experiments may:
- use the provided schemas and sample datasets,
- generate synthetic data following identical formats and sampling rates,
- deploy the provided smart contracts on a local permissioned blockchain.

Future work may include the release of larger synthetic datasets and open benchmarking scenarios once confidentiality constraints allow.

---

## 7. License and Ethical Use

All datasets are released for **research and educational use only** under the project’s main license.  
Any attempt to re-identify farms, locations, or stakeholders is strictly prohibited.

---

For additional details, refer to the `docs/` directory and the main project README.
