from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1000Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1000Result:
    if not key:
        raise ValueError("E_UNIT_1000_INVALID")
    if not value:
        raise ValueError("E_UNIT_1000_INVALID")
    return Unit1000Result(key=key, value=value)
