# horloges-logiques / unit-1213

- Input: typed internal payload
- Output: typed internal result
- Precondition: key and payload are valid and within quota
- Postcondition: exactly one replay-safe local result is produced
- Invariant: no cross-platform state or external call
- Error: `E_UNIT_1213_INVALID`
- Idempotence: replay with the same key returns the same result
- Limit: bounded by local quotas and backpressure
