from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0813Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0813Result:
    if not key:
        raise ValueError("E_UNIT_0813_INVALID")
    if not value:
        raise ValueError("E_UNIT_0813_INVALID")
    return Unit0813Result(key=key, value=value)
