#pragma once

#include <cstdint>
#include <string>
#include <string_view>
#include <vector>

namespace axia::ledger {

// A single ledger entry in minor units (e.g. centimes). Amounts are signed 64-bit integers;
// the engine refuses overflow on accumulation and checks the MP01 AXIA Finance invariants
// described in docs/STATUS-REAL.md: positive amounts, distinct accounts, unique idempotency
// keys, balanced per-currency sums.
struct Entry {
    std::string idempotency_key;
    std::string debit_account;
    std::string credit_account;
    std::int64_t amount_minor = 0;
    std::string currency;
};

enum class ViolationKind {
    EmptyIdempotencyKey,
    DuplicateIdempotencyKey,
    NonPositiveAmount,
    SameAccount,
    EmptyAccount,
    MissingCurrency,
    UnbalancedLedger,
    Overflow,
};

struct Violation {
    ViolationKind kind;
    std::size_t index = 0; // index in the input vector
    std::string message;
};

std::string_view kind_name(ViolationKind kind);

// Validates one batch of entries. The batch must be balanced per currency:
// sum(debit amounts) == sum(credit amounts) for each currency. Never throws.
std::vector<Violation> validate_batch(const std::vector<Entry>& entries);

// True when the batch satisfies every invariant.
bool is_valid(const std::vector<Entry>& entries);

} // namespace axia::ledger
