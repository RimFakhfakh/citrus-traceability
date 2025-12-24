# System Architecture Documentation

This directory contains the **formal architectural documentation** of the proposed IoT–blockchain-based environmental traceability system for citrus agriculture.

The purpose of this documentation is to clearly distinguish:
- the **conceptual reference architecture**, and
- the **pilot-scale proof-of-concept implementation**

in response to reviewers’ concerns regarding generalizability, reusability, and architectural clarity.

---

## 1. Objectives of the Architecture Documentation

This documentation aims to:

- provide a **clear, layered conceptual design** independent of implementation-specific choices,
- explicitly define the **functional goals** of each architectural layer,
- describe the **technical mechanisms** used to achieve these goals,
- demonstrate how operational constraints in rural agricultural environments are addressed,
- support reproducibility and future system extensions.

This separation ensures that the architecture can be reused for other crops, regions, and sustainability indicators beyond the presented pilot study.

---

## 2. Conceptual Architecture Overview

The system is structured as a **multi-layer architecture** composed of five logically independent layers:

1. Data Acquisition Layer  
2. Edge Processing and Connectivity Layer  
3. Blockchain-Based Data Management Layer  
4. Application and Visualization Layer  
5. External Context and Benchmarking Layer  

Each layer is defined by:
- its **functional objectives**,
- the **constraints it addresses**,
- the **technological mechanisms** employed.

---

## 3. Layer-by-Layer Description

### 3.1 Data Acquisition Layer

**Objective:**  
Capture accurate, high-frequency environmental data at the source.

**Key Functions:**
- measurement of water consumption, energy usage, and environmental conditions,
- association of measurements with plots, batches, and supply-chain stages.

**Design Decisions:**
- use of low-cost, low-power IoT sensors,
- sampling intervals between 5 and 15 minutes,
- sensor-level timestamping and unique identification.

This layer is agnostic to network availability and does not assume continuous connectivity.

---

### 3.2 Edge Processing and Connectivity Layer

**Objective:**  
Ensure reliable operation under intermittent connectivity while enabling near real-time responsiveness.

**Key Functions:**
- local data validation and aggregation,
- buffering and store-and-forward synchronization,
- cryptographic hashing prior to blockchain submission.

**Design Decisions:**
- deployment of edge gateways on farms and logistics nodes,
- local storage of validated data during outages,
- asynchronous synchronization with blockchain nodes.

This layer explicitly addresses rural connectivity constraints and scalability across multiple farms.

---

### 3.3 Blockchain-Based Data Management Layer

**Objective:**  
Provide immutable, auditable, and trustworthy traceability records.

**Key Functions:**
- recording of environmental indicators at batch level,
- enforcement of access control and data integrity,
- automation via smart contracts.

**Design Decisions:**
- permissioned blockchain infrastructure,
- hybrid on-chain/off-chain data storage,
- role-based access enforced by smart contracts.

The blockchain layer functions as a trust anchor rather than a high-volume data store.

---

### 3.4 Application and Visualization Layer

**Objective:**  
Transform raw environmental data into actionable and interpretable information for stakeholders.

**Key Functions:**
- role-based dashboards,
- visualization of environmental indicators,
- sustainability reporting and QR-code-based consumer access.

**Design Decisions:**
- multi-role user interface (farmers, transporters, distributors, consumers),
- responsive web-based access,
- secure authentication and audit logging.

---

### 3.5 External Context and Benchmarking Layer

**Objective:**  
Provide contextual baselines necessary for meaningful interpretation of sustainability metrics.

**Key Functions:**
- historical performance comparison,
- integration of crop- and region-specific benchmarks,
- incorporation of external contextual data (climate, soil, regulatory thresholds).

**Design Decisions:**
- separation of contextual data from core traceability records,
- use of reference datasets and time-series storage,
- presentation of contextualized indicators in the user interface.

This layer directly addresses the limitation of presenting raw metrics in isolation.

---

## 4. Conceptual Architecture vs. Pilot Implementation

To preserve generality, the documentation distinguishes between:

- **Conceptual Architecture:**  
  A reusable design blueprint applicable to multiple agri-food contexts.

- **Pilot Implementation:**  
  A limited-scale deployment involving three citrus farms over four weeks, used solely to validate feasibility.

Implementation-specific parameters (number of sensors, geographic area, observation duration) are intentionally excluded from the core architectural definition and documented separately in experimental sections.

---

## 5. Workflow Abstraction

The high-level workflow is defined independently of specific technologies:

1. Environmental data acquisition  
2. Edge-level validation and buffering  
3. Secure anchoring on blockchain  
4. Contextual aggregation and interpretation  
5. Stakeholder visualization and decision support  

This abstraction enables alternative technology stacks to be substituted without altering system logic.

---

## 6. Scalability and Reusability Principles

The architecture is designed according to the following principles:

- **Horizontal scalability:** addition of sensors, plots, and farms without redesign.
- **Functional decoupling:** independent evolution of layers.
- **Technology agnosticism:** compatibility with multiple IoT, blockchain, and UI frameworks.
- **Context extensibility:** integration of new benchmarks or external datasets.

---

## 7. Relationship to the Scientific Evaluation

This architectural documentation supports the experimental validation by:

- providing a verifiable technical foundation,
- clarifying design choices evaluated during the pilot,
- enabling reproducibility without requiring access to confidential raw data.

---

## 8. Reviewer-Oriented Clarifications

This documentation explicitly addresses reviewers’ concerns regarding:
- conflation of conceptual and implementation details,
- lack of architectural density and clarity,
- absence of contextual baselines,
- feasibility under real-world agricultural constraints.

The architecture should therefore be interpreted as a **generalizable reference model**, experimentally validated through a pilot deployment rather than a one-off system.

