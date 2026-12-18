from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0384Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0384Result:
    if not key:
        raise ValueError("E_UNIT_0384_INVALID")
    if not value:
        raise ValueError("E_UNIT_0384_INVALID")
    return Unit0384Result(key=key, value=value)
