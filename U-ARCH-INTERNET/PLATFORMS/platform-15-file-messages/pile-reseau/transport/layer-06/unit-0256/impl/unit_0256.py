from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0256Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0256Result:
    if not key:
        raise ValueError("E_UNIT_0256_INVALID")
    if not value:
        raise ValueError("E_UNIT_0256_INVALID")
    return Unit0256Result(key=key, value=value)
