from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0356Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0356Result:
    if not key:
        raise ValueError("E_UNIT_0356_INVALID")
    if not value:
        raise ValueError("E_UNIT_0356_INVALID")
    return Unit0356Result(key=key, value=value)
