from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0247Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0247Result:
    if not key:
        raise ValueError("E_UNIT_0247_INVALID")
    if not value:
        raise ValueError("E_UNIT_0247_INVALID")
    return Unit0247Result(key=key, value=value)
