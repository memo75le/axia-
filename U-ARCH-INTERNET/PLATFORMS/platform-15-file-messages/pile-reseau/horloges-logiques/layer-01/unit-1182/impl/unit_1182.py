from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1182Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1182Result:
    if not key:
        raise ValueError("E_UNIT_1182_INVALID")
    if not value:
        raise ValueError("E_UNIT_1182_INVALID")
    return Unit1182Result(key=key, value=value)
