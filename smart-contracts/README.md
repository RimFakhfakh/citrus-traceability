# Smart Contracts for Environmental Traceability

This directory contains the **smart contracts used to implement the blockchain layer** of the proposed IoT-enabled environmental traceability system for citrus supply chains.

The smart contracts serve as the **core trust and automation mechanisms** of the platform, ensuring:
- data integrity and immutability,
- traceability of environmental indicators,
- controlled access for authorized stakeholders,
- verifiable linkage between physical product batches and digital environmental records.

---

## 1. Role of Smart Contracts in the System Architecture

Within the layered system architecture described in Section 3 of the paper, smart contracts operate at the **blockchain layer** and interact with:
- IoT gateways submitting validated sensor data,
- off-chain storage services hosting detailed datasets,
- user-facing applications requesting verified sustainability indicators.

Smart contracts do **not perform heavy analytics or AI processing**. Instead, they:
- register environmental data hashes,
- enforce access policies,
- automate traceability logic,
- ensure auditability and transparency.

This design choice preserves scalability and minimizes blockchain overhead.

---

## 2. Directory Structure

smart-contracts/
├── core/
│ ├── TraceabilityContract.sol
│ ├── BatchRegistry.sol
│ └── ActorRegistry.sol
│
├── environmental/
│ ├── WaterUsageContract.sol
│ ├── EnergyConsumptionContract.sol
│ └── EmissionsRecordContract.sol
│
├── access-control/
│ ├── RoleManager.sol
│ └── PermissionPolicy.sol
│
├── interfaces/
│ └── ITraceability.sol
│
└── README.md


---

## 3. Core Contracts

### 3.1 `BatchRegistry.sol`
Maintains the **digital identity of citrus batches**.

Each batch record includes:
- a unique batch identifier (linked to QR codes),
- producer and farm identifiers (anonymized),
- timestamps for creation and lifecycle events,
- references to associated environmental records.

This contract ensures that all environmental data remain consistently linked to a physical product batch.

---

### 3.2 `ActorRegistry.sol`
Registers and authenticates **authorized supply chain actors**, including:
- farmers,
- storage operators,
- transporters,
- distributors,
- auditors.

Actors are identified using blockchain addresses and assigned roles that define their permissions within the system.

---

### 3.3 `TraceabilityContract.sol`
Acts as the **central orchestration contract** by:
- receiving validated data submissions from IoT gateways,
- registering cryptographic hashes of off-chain environmental data,
- linking records to specific batches and lifecycle stages,
- emitting events for traceability and audit purposes.

---

## 4. Environmental Data Contracts

### 4.1 `WaterUsageContract.sol`
Records irrigation-related environmental data:
- water volume per irrigation event,
- timestamps and plot references,
- hash pointers to off-chain sensor logs.

---

### 4.2 `EnergyConsumptionContract.sol`
Registers electricity consumption data from:
- irrigation pumps,
- cold storage systems,
- processing equipment.

Energy usage is stored as hashed records to preserve privacy while enabling verification.

---

### 4.3 `EmissionsRecordContract.sol`
Handles CO₂-equivalent emission records derived from:
- fuel consumption,
- electricity usage,
- fertilizer application (indirect emissions).

Emission factors are applied off-chain; the resulting aggregated values are anchored on-chain.

---

## 5. Access Control and Governance

### 5.1 Role-Based Access Control
The access-control contracts implement **role-based permissions**, ensuring that:
- only authorized IoT gateways can submit data,
- only certified actors can update batch records,
- auditors and regulators can verify data without modification rights.

---

### 5.2 Governance Model
The contracts are designed for **permissioned blockchain environments**, such as:
- Hyperledger Fabric (via chaincode adaptation),
- Ethereum-compatible enterprise networks (e.g., Polygon Edge).

Consensus mechanisms are energy-efficient and do not rely on proof-of-work.

---

## 6. Data Integrity and Verification

To ensure trustworthiness:
- raw sensor data are stored off-chain,
- cryptographic hashes (SHA-256) are computed at the gateway level,
- only hashes and essential metadata are recorded on-chain.

Any attempt to alter off-chain data would result in hash mismatches detectable during audits.

---

## 7. Interaction with Real-Time Data Streams

Smart contracts are invoked by **edge gateways** after:
1. sensor data acquisition,
2. preprocessing and validation,
3. timestamping and batching.

Each blockchain transaction includes:
- a submission timestamp,
- the submitting gateway identity,
- a reference to the associated batch and supply-chain stage.

This provides **verifiable evidence of real-time data ingestion**, aligned with the system workflow.

---

## 8. Deployment and Testing

The contracts were deployed and tested in:
- a local permissioned blockchain environment,
- a pilot deployment involving multiple citrus farms and logistics operators.

Unit and integration tests validated:
- correct role enforcement,
- immutability of registered records,
- consistency between off-chain data and on-chain hashes.

---

## 9. Limitations and Future Extensions

Current smart contracts:
- do not embed AI models or predictive analytics,
- rely on off-chain computation for aggregation and optimization.

Future extensions may include:
- on-chain verification of eco-label compliance,
- automated sustainability scoring rules,
- integration with certification authorities.

---

## 10. Ethical and Practical Considerations

The smart contract design prioritizes:
- minimal data exposure,
- compliance with confidentiality constraints,
- scalability for smallholder and cooperative deployments.

All contracts are provided for **research and demonstration purposes** and should be adapted before production use.

---

For a complete overview of system integration, refer to the main project README and the architecture documentation in the `docs/` directory.
