# Data Flow and Architectural Abstraction

This document describes the end-to-end data flow of the proposed environmental traceability system, emphasizing the separation between the conceptual architecture and its proof-of-concept implementation.

## Conceptual Data Flow

Environmental data originate at the physical sensing layer, where distributed sensors capture real-time measurements related to temperature, humidity, water consumption, energy usage, and associated carbon emissions.

These raw measurements are immediately processed at the edge layer, where each data point is timestamped at the point of acquisition and stored in persistent local buffers. This design ensures data continuity during intermittent network connectivity and provides verifiable evidence of real-time data capture.

Once network connectivity is available, validated data batches are transmitted to the blockchain layer. Smart contracts enforce structural validation, batch association, and access control rules before anchoring cryptographic hashes of the data to the distributed ledger. The full datasets are stored off-chain to ensure scalability while maintaining integrity guarantees.

Finally, authorized stakeholders access the data through role-based user interfaces. Producers and distributors interact with aggregated environmental indicators, while consumers access simplified sustainability information via QR codes linked to blockchain records.

## Abstraction vs. Implementation

While the conceptual architecture defines functional layers and data responsibilities, the proof-of-concept implementation uses Python-based edge services, a permissioned blockchain network, and web-based dashboards. These technological choices are illustrative and can be replaced without altering the core architectural principles.

This layered abstraction enhances the system’s generalizability, reusability, and adaptability across different agricultural contexts and regulatory environments.
