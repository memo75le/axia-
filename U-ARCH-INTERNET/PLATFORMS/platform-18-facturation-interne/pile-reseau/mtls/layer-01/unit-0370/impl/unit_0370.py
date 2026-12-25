from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0370Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0370Result:
    if not key:
        raise ValueError("E_UNIT_0370_INVALID")
    if not value:
        raise ValueError("E_UNIT_0370_INVALID")
    return Unit0370Result(key=key, value=value)
