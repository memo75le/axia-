from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0431Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0431Result:
    if not key:
        raise ValueError("E_UNIT_0431_INVALID")
    if not value:
        raise ValueError("E_UNIT_0431_INVALID")
    return Unit0431Result(key=key, value=value)
