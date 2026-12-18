from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1256Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1256Result:
    if not key:
        raise ValueError("E_UNIT_1256_INVALID")
    if not value:
        raise ValueError("E_UNIT_1256_INVALID")
    return Unit1256Result(key=key, value=value)
