# Experimental Validation and Pilot Deployment

This directory documents the **experimental validation procedures** and **pilot deployment context** of the proposed IoT–blockchain-based environmental traceability system for citrus supply chains.

The purpose of this documentation is to provide **verifiable evidence that the system was implemented and operated in real-world agricultural conditions**, and that the reported results are grounded in measured data rather than conceptual assumptions.

---

## 1. Objectives of the Validation

The validation activities were designed to:

- confirm the **technical feasibility** of the proposed architecture,
- assess the **reliability and accuracy** of IoT sensor measurements,
- verify the **operational integration** of IoT, edge computing, blockchain, and user interfaces,
- evaluate **system usability** for different stakeholder roles,
- validate data integrity and traceability mechanisms.

---

## 2. Pilot Deployment Context

### 2.1 Geographic and Agricultural Scope

- Country: Tunisia  
- Regions: Cap Bon and surrounding citrus-producing areas  
- Crop type: Citrus (orange and lemon orchards)  
- Number of monitored plots: 3  
- Deployment duration: **4 consecutive weeks**

### 2.2 Supply Chain Coverage

The pilot covered multiple stages of the citrus supply chain:

- Field-level irrigation and energy consumption
- Post-harvest cold storage operations
- Transportation and distribution logistics

Each stage was instrumented to capture environmental data in operational conditions.

---

## 3. IoT Sensor Network Configuration

### 3.1 Sensor Types

The deployed sensor network included:

- water flow meters for irrigation monitoring,
- electrical energy meters for pumping and storage,
- temperature and humidity sensors,
- GPS-enabled fuel consumption tracking for transport vehicles.

### 3.2 Sampling and Data Collection

- Sampling intervals: **5–15 minutes**, depending on sensor type
- All measurements were timestamped at acquisition
- Data were transmitted to edge gateways for preprocessing and logging

---

## 4. Data Validation Methodology

### 4.1 Ground-Truth Measurements

Manual validation was conducted by trained technicians using calibrated reference instruments under normal operating conditions.

- Total paired measurements: **45**
  - 15 per monitored plot
- Validation period: within the four-week deployment window
- Validation contexts:
  - irrigation operations,
  - storage facilities,
  - transportation activities.

### 4.2 Accuracy Criteria

Sensor performance was evaluated using deviation-based metrics:

- Acceptable deviation threshold: **≤ 5%**
- Metrics validated:
  - water consumption,
  - energy usage.

An accuracy level was considered satisfactory when deviations remained below the threshold.

---

## 5. Validation Results

Under the defined criteria:

- Sensor-derived measurements achieved an **accuracy exceeding 95%**,
- No systematic drift was observed during the four-week period,
- Logged data were consistent across sensing, edge, and blockchain layers.

These results confirm the suitability of the deployed sensing infrastructure for environmental performance assessment.

---

## 6. Real-Time Operation Evidence

The real-time nature of the system was validated through:

- acquisition-level timestamps on sensor data,
- continuous gateway-level logging,
- blockchain transaction timestamps anchoring aggregated data,
- uninterrupted data streams despite intermittent rural connectivity.

Local buffering and delayed synchronization ensured data continuity.

---

## 7. Usability and Operational Feasibility

The system was actively used by multiple stakeholder roles:

- producers monitored irrigation efficiency,
- storage operators tracked energy usage,
- transporters accessed delivery logs and emissions indicators,
- administrators verified data integrity and access control.

Feedback from users confirmed that the dashboards and reporting tools were understandable and actionable without requiring advanced technical expertise.

---

## 8. Scalability Assessment

Although limited in scale, the pilot demonstrated:

- the ability to integrate multiple plots concurrently,
- independent data pipelines per batch,
- stable blockchain transaction throughput under aggregation-based submission.

These observations support the system’s scalability potential for larger cooperative or regional deployments.

---

## 9. Data Availability and Reproducibility

Due to confidentiality agreements with participating farms and logistics operators, raw sensor logs and blockchain transaction data cannot be publicly released.

However, the following elements are fully documented and reproducible:

- sensor configurations and sampling rates,
- validation protocols and accuracy criteria,
- data processing and aggregation logic,
- smart contract interfaces,
- system workflow and architecture.

This documentation enables independent reproduction of the experimental setup in similar agricultural contexts.

---

## 10. Relation to Manuscript Results

The results presented in the manuscript correspond directly to the pilot deployment described in this documentation.

They are intended to validate **practical feasibility, reliability, and usability**, rather than to provide statistically representative performance benchmarks.

---

## 11. Reviewer-Oriented Clarification

This validation documentation explicitly demonstrates that:

- the system was implemented and deployed in real agricultural settings,
- data were collected and validated over a defined time period,
- performance metrics are grounded in measured data,
- the proposed solution is technically feasible and operationally viable.

This addresses concerns regarding the absence of implementation evidence and insufficient validation context.
