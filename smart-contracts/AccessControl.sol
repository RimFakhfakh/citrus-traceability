// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract AccessControl {

    address public admin;

    enum Role { NONE, FARMER, TRANSPORTER, DISTRIBUTOR, AUDITOR }

    mapping(address => Role) private roles;

    event RoleGranted(address indexed account, Role role);
    event RoleRevoked(address indexed account);

    modifier onlyAdmin() {
        require(msg.sender == admin, "Access denied: admin only");
        _;
    }

    modifier onlyAuthorized() {
        require(roles[msg.sender] != Role.NONE, "Access denied");
        _;
    }

    constructor() {
        admin = msg.sender;
        roles[msg.sender] = Role.AUDITOR;
    }

    function grantRole(address _account, Role _role) external onlyAdmin {
        require(_role != Role.NONE, "Invalid role");
        roles[_account] = _role;
        emit RoleGranted(_account, _role);
    }

    function revokeRole(address _account) external onlyAdmin {
        roles[_account] = Role.NONE;
        emit RoleRevoked(_account);
    }

    function getRole(address _account) external view returns (Role) {
        return roles[_account];
    }

    function hasRole(address _account, Role _role) external view returns (bool) {
        return roles[_account] == _role;
    }
}
