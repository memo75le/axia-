from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0595Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0595Result:
    if not key:
        raise ValueError("E_UNIT_0595_INVALID")
    if not value:
        raise ValueError("E_UNIT_0595_INVALID")
    return Unit0595Result(key=key, value=value)
