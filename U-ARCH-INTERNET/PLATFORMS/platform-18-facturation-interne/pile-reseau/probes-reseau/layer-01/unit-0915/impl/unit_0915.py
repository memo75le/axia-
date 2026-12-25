from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0915Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0915Result:
    if not key:
        raise ValueError("E_UNIT_0915_INVALID")
    if not value:
        raise ValueError("E_UNIT_0915_INVALID")
    return Unit0915Result(key=key, value=value)
