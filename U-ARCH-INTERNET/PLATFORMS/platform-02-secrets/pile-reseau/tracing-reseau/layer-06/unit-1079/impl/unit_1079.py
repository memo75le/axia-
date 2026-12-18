from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1079Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1079Result:
    if not key:
        raise ValueError("E_UNIT_1079_INVALID")
    if not value:
        raise ValueError("E_UNIT_1079_INVALID")
    return Unit1079Result(key=key, value=value)
