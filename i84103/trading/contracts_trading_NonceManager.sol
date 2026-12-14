// SPDX-License-Identifier: GPL-3.0
pragma solidity ^0.8.12;

import "./INonceManager.sol";

/**
 * nonce management functionality
 */
contract NonceManager is INonceManager {
    error ArrayLengthMismatch();
    /**
     * The next valid sequence number for a given nonce key.
     */
    mapping(address => mapping(uint192 => uint256)) public nonceSequenceNumber;

    function getNonces(
        address[] calldata senders,
        uint192[] calldata keys
    ) public view override returns (uint256[] memory nonces) {
        if (senders.length != keys.length) revert ArrayLengthMismatch();
        nonces = new uint256[](senders.length);
        for (uint256 i = 0; i < senders.length; i++) {
            nonces[i] = nonceSequenceNumber[senders[i]][keys[i]] | (uint256(keys[i]) << 64);
        }
    }

    // allow an account to manually increment its own nonce.
    // (mainly so that during construction nonce can be made non-zero,
    // to "absorb" the gas cost of first nonce increment to 1st transaction (construction),
    // not to 2nd transaction)
    function incrementNonce(uint192 key) public override {
        nonceSequenceNumber[msg.sender][key]++;
    }

    /**
     * validate nonce uniqueness for an account.
     */
    function validateAndUpdateNonce(address sender, uint256 nonce) internal returns (bool) {
        uint192 key = uint192(nonce >> 64);
        uint64 seq = uint64(nonce);
        return nonceSequenceNumber[sender][key]++ == seq;
    }
}
