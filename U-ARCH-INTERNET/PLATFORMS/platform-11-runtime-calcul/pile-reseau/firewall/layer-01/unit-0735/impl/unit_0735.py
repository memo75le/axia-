from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0735Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0735Result:
    if not key:
        raise ValueError("E_UNIT_0735_INVALID")
    if not value:
        raise ValueError("E_UNIT_0735_INVALID")
    return Unit0735Result(key=key, value=value)
