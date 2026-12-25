from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0499Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0499Result:
    if not key:
        raise ValueError("E_UNIT_0499_INVALID")
    if not value:
        raise ValueError("E_UNIT_0499_INVALID")
    return Unit0499Result(key=key, value=value)
