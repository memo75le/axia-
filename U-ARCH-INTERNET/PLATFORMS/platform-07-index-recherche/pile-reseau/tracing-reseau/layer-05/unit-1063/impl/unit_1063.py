from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1063Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1063Result:
    if not key:
        raise ValueError("E_UNIT_1063_INVALID")
    if not value:
        raise ValueError("E_UNIT_1063_INVALID")
    return Unit1063Result(key=key, value=value)
