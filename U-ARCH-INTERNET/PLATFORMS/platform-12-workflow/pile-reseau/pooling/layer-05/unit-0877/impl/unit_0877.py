from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0877Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0877Result:
    if not key:
        raise ValueError("E_UNIT_0877_INVALID")
    if not value:
        raise ValueError("E_UNIT_0877_INVALID")
    return Unit0877Result(key=key, value=value)
