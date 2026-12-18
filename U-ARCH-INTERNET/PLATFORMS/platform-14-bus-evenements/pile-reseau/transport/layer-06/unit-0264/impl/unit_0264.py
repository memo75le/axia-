from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0264Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0264Result:
    if not key:
        raise ValueError("E_UNIT_0264_INVALID")
    if not value:
        raise ValueError("E_UNIT_0264_INVALID")
    return Unit0264Result(key=key, value=value)
