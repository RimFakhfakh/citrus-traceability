# QR Code Interface Specification

## Overview

QR codes serve as the primary link between physical citrus products and their digital traceability records. Each QR code uniquely identifies a product batch and provides secure access to verified environmental and logistical information.

## QR Code Content

The QR code encodes:
- A unique batch identifier
- A secure URL or decentralized identifier (DID)
- A checksum or cryptographic reference to prevent tampering

## Interaction Workflow

1. The user scans the QR code using a mobile device.
2. The system retrieves the corresponding batch record.
3. Environmental indicators and traceability data are fetched from verified sources.
4. Aggregated information is displayed according to user role (consumer or distributor).

## Security Considerations

- QR codes reference blockchain-anchored batch identifiers
- No sensitive raw data are embedded directly in the QR code
- Tampering attempts can be detected through hash verification

## Role in Traceability

The QR code interface ensures:
- Physical–digital linkage of products
- End-to-end transparency across the supply chain
- Accessibility of sustainability data for non-technical users
