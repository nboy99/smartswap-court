# Internet Court deal flow

This demo follows the Internet Court Skill's **Adjudicated** trust level.

## Before execution

The two parties should agree on a machine-readable deal record:

```json
{
  "dealId": "swap-demo-001",
  "executionProvider": "LI.FI",
  "sourceChain": 1,
  "destinationChain": 8453,
  "sourceToken": "Ethereum USDC",
  "destinationToken": "Base USDC",
  "minimumReceived": "0.99",
  "evidenceSource": "LI.FI transfer status API",
  "adjudicator": "GenLayer Intelligent Contract",
  "disputeTrigger": "Either party disputes completion or amount received"
}
```

## During / after execution

1. LI.FI produces the route and transaction request; the user signs in their wallet.
2. The client records the transaction hash and source chain.
3. The backend fetches LI.FI `/status` evidence.
4. The parties can submit that evidence and the original terms to the GenLayer contract.
5. GenLayer's Intelligent Contract evaluates whether the evidence supports the agreed result.
6. The verdict is recorded by GenLayer consensus.

## What is and is not implemented

Implemented in this repository:
- LI.FI live quote endpoint proxy.
- LI.FI status endpoint proxy.
- GenLayer Intelligent Contract review function.
- A simple demo UI and documented deal schema.

Not implemented yet:
- Internet Court agent runtime / skill execution in an agent harness.
- Wallet signing and actual swap execution.
- Cryptographic attestation of the LI.FI evidence inside GenLayer.
- Escrow or automatic refund/release enforcement.
- Automated GenLayerJS frontend submission and deployed contract address.

For the actual Internet Court skill mechanics, install or load the official skill and its `integrations/genlayer-intelligent-contracts` connector. Do not treat this document as a replacement for the official skill.
