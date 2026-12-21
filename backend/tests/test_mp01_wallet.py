import pytest

from app.platforms.mp01.wallet import (
    IdempotencyConflict,
    InsufficientFunds,
    WalletAccount,
    WalletDomainError,
    WalletLedger,
)


def build_ledger():
    ledger = WalletLedger()
    ledger.add_account(WalletAccount("wallet-a", "user-a", "XAF", 20_000))
    ledger.add_account(WalletAccount("wallet-b", "user-b", "XAF"))
    return ledger


def test_transfer_updates_both_balances_and_is_idempotent():
    ledger = build_ledger()

    first = ledger.transfer(
        source_account_id="wallet-a",
        destination_account_id="wallet-b",
        amount_units=2_500,
        idempotency_key="transfer-001",
    )
    retry = ledger.transfer(
        source_account_id="wallet-a",
        destination_account_id="wallet-b",
        amount_units=2_500,
        idempotency_key="transfer-001",
    )

    assert retry == first
    assert ledger.get_account("wallet-a").balance_units == 17_500
    assert ledger.get_account("wallet-b").balance_units == 2_500


def test_transfer_rejects_insufficient_funds_without_changing_balances():
    ledger = build_ledger()

    with pytest.raises(InsufficientFunds):
        ledger.transfer(
            source_account_id="wallet-a",
            destination_account_id="wallet-b",
            amount_units=20_001,
            idempotency_key="transfer-too-large",
        )

    assert ledger.get_account("wallet-a").balance_units == 20_000
    assert ledger.get_account("wallet-b").balance_units == 0


def test_transfer_rejects_idempotency_key_reuse_with_different_amount():
    ledger = build_ledger()
    ledger.transfer(
        source_account_id="wallet-a",
        destination_account_id="wallet-b",
        amount_units=1_000,
        idempotency_key="transfer-002",
    )

    with pytest.raises(IdempotencyConflict):
        ledger.transfer(
            source_account_id="wallet-a",
            destination_account_id="wallet-b",
            amount_units=2_000,
            idempotency_key="transfer-002",
        )


def test_transfer_rejects_currency_mismatch_and_fractional_amounts():
    ledger = WalletLedger()
    ledger.add_account(WalletAccount("wallet-xaf", "user-a", "XAF", 5_000))
    ledger.add_account(WalletAccount("wallet-usd", "user-b", "USD"))

    with pytest.raises(WalletDomainError, match="currency conversion"):
        ledger.transfer(
            source_account_id="wallet-xaf",
            destination_account_id="wallet-usd",
            amount_units=100,
            idempotency_key="cross-currency",
        )
    with pytest.raises(WalletDomainError, match="positive integer"):
        ledger.transfer(
            source_account_id="wallet-xaf",
            destination_account_id="wallet-xaf-other",
            amount_units=1.5,
            idempotency_key="fractional",
        )
