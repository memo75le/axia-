from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0532Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0532Result:
    if not key:
        raise ValueError("E_UNIT_0532_INVALID")
    if not value:
        raise ValueError("E_UNIT_0532_INVALID")
    return Unit0532Result(key=key, value=value)
