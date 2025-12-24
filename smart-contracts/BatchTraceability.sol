// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "./AccessControl.sol";

contract BatchTraceability {

    AccessControl public accessControl;

    struct Batch {
        string batchId;
        string productType;
        uint256 creationTime;
        address producer;
        bool exists;
    }

    mapping(string => Batch) private batches;

    event BatchCreated(
        string indexed batchId,
        string productType,
        address indexed producer,
        uint256 timestamp
    );

    modifier onlyFarmer() {
        require(
            accessControl.hasRole(msg.sender, AccessControl.Role.FARMER),
            "Only farmers allowed"
        );
        _;
    }

    constructor(address _accessControl) {
        accessControl = AccessControl(_accessControl);
    }

    function createBatch(
        string calldata _batchId,
        string calldata _productType
    ) external onlyFarmer {

        require(!batches[_batchId].exists, "Batch already exists");

        batches[_batchId] = Batch({
            batchId: _batchId,
            productType: _productType,
            creationTime: block.timestamp,
            producer: msg.sender,
            exists: true
        });

        emit BatchCreated(
            _batchId,
            _productType,
            msg.sender,
            block.timestamp
        );
    }

    function getBatch(string calldata _batchId)
        external
        view
        returns (
            string memory,
            string memory,
            uint256,
            address
        )
    {
        require(batches[_batchId].exists, "Batch not found");

        Batch memory b = batches[_batchId];
        return (
            b.batchId,
            b.productType,
            b.creationTime,
            b.producer
        );
    }
}
