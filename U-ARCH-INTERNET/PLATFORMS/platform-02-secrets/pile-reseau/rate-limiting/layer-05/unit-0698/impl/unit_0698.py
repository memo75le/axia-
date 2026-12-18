from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0698Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0698Result:
    if not key:
        raise ValueError("E_UNIT_0698_INVALID")
    if not value:
        raise ValueError("E_UNIT_0698_INVALID")
    return Unit0698Result(key=key, value=value)
