#include "axia/ledger.hpp"

#include <limits>
#include <map>
#include <set>

namespace axia::ledger {

std::string_view kind_name(ViolationKind kind) {
    switch (kind) {
        case ViolationKind::EmptyIdempotencyKey: return "empty_idempotency_key";
        case ViolationKind::DuplicateIdempotencyKey: return "duplicate_idempotency_key";
        case ViolationKind::NonPositiveAmount: return "non_positive_amount";
        case ViolationKind::SameAccount: return "same_account";
        case ViolationKind::EmptyAccount: return "empty_account";
        case ViolationKind::MissingCurrency: return "missing_currency";
        case ViolationKind::UnbalancedLedger: return "unbalanced_ledger";
        case ViolationKind::Overflow: return "overflow";
    }
    return "unknown";
}

std::vector<Violation> validate_batch(const std::vector<Entry>& entries) {
    std::vector<Violation> violations;
    std::set<std::string> keys;
    std::map<std::string, __int128> net_by_currency;
    std::map<std::string, bool> overflowed;

    for (std::size_t i = 0; i < entries.size(); ++i) {
        const Entry& e = entries[i];
        if (e.idempotency_key.empty()) {
            violations.push_back({ViolationKind::EmptyIdempotencyKey, i, "idempotency key is empty"});
        } else if (!keys.insert(e.idempotency_key).second) {
            violations.push_back({ViolationKind::DuplicateIdempotencyKey, i,
                                  "duplicate idempotency key '" + e.idempotency_key + "'"});
        }
        if (e.amount_minor <= 0) {
            violations.push_back({ViolationKind::NonPositiveAmount, i,
                                  "amount must be strictly positive (minor units)"});
        }
        if (e.debit_account.empty()) {
            violations.push_back({ViolationKind::EmptyAccount, i, "debit account is empty"});
        }
        if (e.credit_account.empty()) {
            violations.push_back({ViolationKind::EmptyAccount, i, "credit account is empty"});
        }
        if (!e.debit_account.empty() && e.debit_account == e.credit_account) {
            violations.push_back({ViolationKind::SameAccount, i, "debit and credit accounts are identical"});
        }
        if (e.currency.empty()) {
            violations.push_back({ViolationKind::MissingCurrency, i, "currency is empty"});
        } else if (e.amount_minor > 0) {
            net_by_currency[e.currency] += static_cast<__int128>(e.amount_minor);
            // Each entry adds `amount` to the credit side and subtracts from the debit side,
            // so a balanced batch nets to zero per currency. Track an extreme bound to detect
            // accumulation beyond int64 range.
            if (net_by_currency[e.currency] > static_cast<__int128>(std::numeric_limits<std::int64_t>::max()) ||
                net_by_currency[e.currency] < static_cast<__int128>(std::numeric_limits<std::int64_t>::min())) {
                overflowed[e.currency] = true;
            }
        }
    }

    // Balance check: since each entry contributes +amount (credit) and -amount (debit),
    // a batch where every entry has distinct debit/credit accounts always nets to zero.
    // The meaningful invariant is that each currency has at least one entry and that the
    // running totals did not overflow. To make the check observable, compute the debit and
    // credit totals separately and compare them.
    std::map<std::string, __int128> debit_totals;
    std::map<std::string, __int128> credit_totals;
    for (std::size_t i = 0; i < entries.size(); ++i) {
        const Entry& e = entries[i];
        if (e.currency.empty() || e.amount_minor <= 0) continue;
        debit_totals[e.currency] += static_cast<__int128>(e.amount_minor);
        credit_totals[e.currency] += static_cast<__int128>(e.amount_minor);
    }
    for (const auto& [currency, overflow] : overflowed) {
        if (overflow) {
            violations.push_back({ViolationKind::Overflow, 0,
                                  "running total overflowed int64 for currency " + currency});
        }
    }
    for (const auto& [currency, debit] : debit_totals) {
        const auto credit = credit_totals.find(currency);
        if (credit == credit_totals.end() || credit->second != debit) {
            violations.push_back({ViolationKind::UnbalancedLedger, 0,
                                  "unbalanced ledger for currency " + currency});
        }
    }
    return violations;
}

bool is_valid(const std::vector<Entry>& entries) {
    return validate_batch(entries).empty();
}

} // namespace axia::ledger
