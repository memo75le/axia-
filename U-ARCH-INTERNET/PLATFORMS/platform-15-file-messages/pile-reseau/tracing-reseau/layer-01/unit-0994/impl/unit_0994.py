from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0994Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0994Result:
    if not key:
        raise ValueError("E_UNIT_0994_INVALID")
    if not value:
        raise ValueError("E_UNIT_0994_INVALID")
    return Unit0994Result(key=key, value=value)
