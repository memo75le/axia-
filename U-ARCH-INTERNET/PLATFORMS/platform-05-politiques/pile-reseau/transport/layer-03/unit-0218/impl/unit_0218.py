from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0218Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0218Result:
    if not key:
        raise ValueError("E_UNIT_0218_INVALID")
    if not value:
        raise ValueError("E_UNIT_0218_INVALID")
    return Unit0218Result(key=key, value=value)
