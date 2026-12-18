from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0097Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0097Result:
    if not key:
        raise ValueError("E_UNIT_0097_INVALID")
    if not value:
        raise ValueError("E_UNIT_0097_INVALID")
    return Unit0097Result(key=key, value=value)
