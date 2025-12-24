# Sensor Calibration Protocol

## Purpose
This document describes the calibration procedures applied to environmental sensors used in the pilot deployment of the IoT-enabled citrus traceability system. Calibration ensures consistency, reliability, and comparability of measurements across devices and deployment sites.

## Calibration Scope
The calibration protocol applies to:
- Water flow sensors
- Energy consumption meters
- Temperature and humidity sensors
- Derived CO₂ emission indicators based on energy and fuel usage

## Initial Calibration
Prior to deployment, all sensors were calibrated in controlled conditions using manufacturer-recommended procedures:
- Water flow sensors were calibrated against known volumetric references
- Energy meters were verified using standardized electrical loads
- Temperature and humidity sensors were compared against reference instruments

Calibration parameters and offsets were recorded and stored locally at the edge layer.

## Field Verification
During the pilot deployment, periodic verification was conducted:
- Spot-check measurements were taken manually at selected intervals
- Sensor readings were compared against portable reference instruments
- Deviations beyond predefined tolerance thresholds triggered recalibration or sensor replacement

## Handling Sensor Drift
Potential sensor drift was addressed through:
- Continuous monitoring of value stability
- Detection of long-term deviations using rolling averages
- Flagging abnormal trends for operator review

While automated self-calibration was not implemented in the pilot phase, the architecture supports future integration of adaptive calibration mechanisms.

## Limitations
Calibration procedures were sufficient for pilot-scale validation but do not replace laboratory-grade certification. The protocol aims to ensure internal consistency rather than absolute metrological precision.
