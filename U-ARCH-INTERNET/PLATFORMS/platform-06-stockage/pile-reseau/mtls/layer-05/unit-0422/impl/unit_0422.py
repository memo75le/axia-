from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0422Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0422Result:
    if not key:
        raise ValueError("E_UNIT_0422_INVALID")
    if not value:
        raise ValueError("E_UNIT_0422_INVALID")
    return Unit0422Result(key=key, value=value)
