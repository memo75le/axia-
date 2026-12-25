from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0612Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0612Result:
    if not key:
        raise ValueError("E_UNIT_0612_INVALID")
    if not value:
        raise ValueError("E_UNIT_0612_INVALID")
    return Unit0612Result(key=key, value=value)
