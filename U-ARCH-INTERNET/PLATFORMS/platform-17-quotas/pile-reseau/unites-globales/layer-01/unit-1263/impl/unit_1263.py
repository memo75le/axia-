from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1263Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1263Result:
    if not key:
        raise ValueError("E_UNIT_1263_INVALID")
    if not value:
        raise ValueError("E_UNIT_1263_INVALID")
    return Unit1263Result(key=key, value=value)
