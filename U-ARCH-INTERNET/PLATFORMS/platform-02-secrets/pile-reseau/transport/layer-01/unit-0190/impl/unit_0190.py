from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0190Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0190Result:
    if not key:
        raise ValueError("E_UNIT_0190_INVALID")
    if not value:
        raise ValueError("E_UNIT_0190_INVALID")
    return Unit0190Result(key=key, value=value)
