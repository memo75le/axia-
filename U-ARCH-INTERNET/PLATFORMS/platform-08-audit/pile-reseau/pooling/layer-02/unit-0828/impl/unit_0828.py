from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0828Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0828Result:
    if not key:
        raise ValueError("E_UNIT_0828_INVALID")
    if not value:
        raise ValueError("E_UNIT_0828_INVALID")
    return Unit0828Result(key=key, value=value)
