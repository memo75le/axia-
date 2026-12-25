from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0229Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0229Result:
    if not key:
        raise ValueError("E_UNIT_0229_INVALID")
    if not value:
        raise ValueError("E_UNIT_0229_INVALID")
    return Unit0229Result(key=key, value=value)
