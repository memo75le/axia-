from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1260Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1260Result:
    if not key:
        raise ValueError("E_UNIT_1260_INVALID")
    if not value:
        raise ValueError("E_UNIT_1260_INVALID")
    return Unit1260Result(key=key, value=value)
