from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0544Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0544Result:
    if not key:
        raise ValueError("E_UNIT_0544_INVALID")
    if not value:
        raise ValueError("E_UNIT_0544_INVALID")
    return Unit0544Result(key=key, value=value)
