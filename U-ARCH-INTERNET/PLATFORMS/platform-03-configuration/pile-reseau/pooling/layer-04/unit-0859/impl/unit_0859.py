from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0859Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0859Result:
    if not key:
        raise ValueError("E_UNIT_0859_INVALID")
    if not value:
        raise ValueError("E_UNIT_0859_INVALID")
    return Unit0859Result(key=key, value=value)
