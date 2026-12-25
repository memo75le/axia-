from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0232Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0232Result:
    if not key:
        raise ValueError("E_UNIT_0232_INVALID")
    if not value:
        raise ValueError("E_UNIT_0232_INVALID")
    return Unit0232Result(key=key, value=value)
