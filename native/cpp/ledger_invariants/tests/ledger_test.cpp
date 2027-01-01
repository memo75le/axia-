#include "axia/ledger.hpp"

#include <iostream>
#include <string>
#include <vector>

using namespace axia::ledger;

namespace {

int failures = 0;

void expect(bool condition, const std::string& label) {
    if (!condition) {
        ++failures;
        std::cerr << "FAIL: " << label << '\n';
    }
}

Entry make(const std::string& key, const std::string& from, const std::string& to, std::int64_t amount,
           const std::string& currency = "XAF") {
    return Entry{key, from, to, amount, currency};
}

void test_valid_batch() {
    const std::vector<Entry> batch = {
        make("K1", "ACC-A", "ACC-B", 1000),
        make("K2", "ACC-B", "ACC-C", 250),
        make("K3", "ACC-C", "ACC-A", 750),
    };
    expect(is_valid(batch), "valid batch accepted");
}

void test_empty_idempotency_key() {
    const std::vector<Entry> batch = {make("", "ACC-A", "ACC-B", 100)};
    const auto v = validate_batch(batch);
    bool found = false;
    for (const auto& x : v) found = found || x.kind == ViolationKind::EmptyIdempotencyKey;
    expect(found, "empty idempotency key reported");
}

void test_duplicate_key() {
    const std::vector<Entry> batch = {make("K1", "ACC-A", "ACC-B", 100), make("K1", "ACC-A", "ACC-C", 50)};
    const auto v = validate_batch(batch);
    bool found = false;
    for (const auto& x : v) found = found || x.kind == ViolationKind::DuplicateIdempotencyKey;
    expect(found, "duplicate idempotency key reported");
}

void test_non_positive_amount() {
    const std::vector<Entry> batch = {make("K1", "ACC-A", "ACC-B", 0), make("K2", "ACC-A", "ACC-B", -50)};
    const auto v = validate_batch(batch);
    int count = 0;
    for (const auto& x : v) count += (x.kind == ViolationKind::NonPositiveAmount) ? 1 : 0;
    expect(count == 2, "zero and negative amounts reported");
}

void test_same_account_and_empty_account() {
    const std::vector<Entry> batch = {make("K1", "ACC-A", "ACC-A", 100), make("K2", "", "ACC-B", 100)};
    const auto v = validate_batch(batch);
    bool same = false;
    bool empty = false;
    for (const auto& x : v) {
        same = same || x.kind == ViolationKind::SameAccount;
        empty = empty || x.kind == ViolationKind::EmptyAccount;
    }
    expect(same, "same account reported");
    expect(empty, "empty account reported");
}

void test_missing_currency() {
    const std::vector<Entry> batch = {make("K1", "ACC-A", "ACC-B", 100, "")};
    const auto v = validate_batch(batch);
    bool found = false;
    for (const auto& x : v) found = found || x.kind == ViolationKind::MissingCurrency;
    expect(found, "missing currency reported");
}

void test_overflow_accumulation() {
    std::vector<Entry> batch;
    const std::int64_t big = std::int64_t{1} << 62;
    for (int i = 0; i < 4; ++i) {
        batch.push_back(make("K" + std::to_string(i), "ACC-A", "ACC-B", big));
    }
    const auto v = validate_batch(batch);
    bool found = false;
    for (const auto& x : v) found = found || x.kind == ViolationKind::Overflow;
    expect(found, "overflow reported");
}

void test_empty_batch_is_valid() {
    const std::vector<Entry> batch;
    expect(is_valid(batch), "empty batch valid");
}

} // namespace

int main() {
    test_valid_batch();
    test_empty_idempotency_key();
    test_duplicate_key();
    test_non_positive_amount();
    test_same_account_and_empty_account();
    test_missing_currency();
    test_overflow_accumulation();
    test_empty_batch_is_valid();
    if (failures == 0) std::cout << "axia_ledger_test: all tests passed\n";
    return failures == 0 ? 0 : 1;
}
