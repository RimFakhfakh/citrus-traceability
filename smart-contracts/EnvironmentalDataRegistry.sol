// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "./AccessControl.sol";
import "./BatchTraceability.sol";

contract EnvironmentalDataRegistry {

    AccessControl public accessControl;
    BatchTraceability public batchRegistry;

    struct EnvironmentalRecord {
        uint256 timestamp;
        uint256 waterLiters;
        uint256 energyKWh;
        uint256 co2Grams;
        string stage; // cultivation, storage, transport
    }

    mapping(string => EnvironmentalRecord[]) private records;

    event EnvironmentalDataLogged(
        string indexed batchId,
        uint256 timestamp,
        string stage
    );

    modifier onlyAuthorized() {
        require(
            accessControl.getRole(msg.sender) != AccessControl.Role.NONE,
            "Unauthorized"
        );
        _;
    }

    constructor(
        address _accessControl,
        address _batchRegistry
    ) {
        accessControl = AccessControl(_accessControl);
        batchRegistry = BatchTraceability(_batchRegistry);
    }

    function logEnvironmentalData(
        string calldata _batchId,
        uint256 _waterLiters,
        uint256 _energyKWh,
        uint256 _co2Grams,
        string calldata _stage
    ) external onlyAuthorized {

        records[_batchId].push(
            EnvironmentalRecord({
                timestamp: block.timestamp,
                waterLiters: _waterLiters,
                energyKWh: _energyKWh,
                co2Grams: _co2Grams,
                stage: _stage
            })
        );

        emit EnvironmentalDataLogged(
            _batchId,
            block.timestamp,
            _stage
        );
    }

    function getEnvironmentalRecords(string calldata _batchId)
        external
        view
        returns (EnvironmentalRecord[] memory)
    {
        return records[_batchId];
    }
}
