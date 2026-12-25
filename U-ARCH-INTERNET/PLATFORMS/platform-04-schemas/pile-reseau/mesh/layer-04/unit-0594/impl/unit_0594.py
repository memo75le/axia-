from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0594Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0594Result:
    if not key:
        raise ValueError("E_UNIT_0594_INVALID")
    if not value:
        raise ValueError("E_UNIT_0594_INVALID")
    return Unit0594Result(key=key, value=value)
