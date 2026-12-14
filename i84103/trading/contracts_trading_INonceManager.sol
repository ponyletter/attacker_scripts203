// SPDX-License-Identifier: GPL-3.0
pragma solidity ^0.8.12;

interface INonceManager {
    /**
     * Return the list of next nonce for this sender corresponding to list key
     *
     * @param senders the account addresses
     * @param keys the high 192 bit of the nonces
     * @return nonces a full nonce to pass for next fulfill with this sender.
     */
    function getNonces(
        address[] calldata senders,
        uint192[] calldata keys
    ) external view returns (uint256[] memory nonces);

    /**
     * Manually increment the nonce of the sender.
     * This method is exposed just for completeness..
     * Account does NOT need to call it
     * Possible use-case is call it with various keys to "initialize" their nonces to one, so that future
     * Transactions will not pay extra for the first transaction with a given key.
     */
    function incrementNonce(uint192 key) external;
}
