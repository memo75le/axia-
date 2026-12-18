from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0808Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0808Result:
    if not key:
        raise ValueError("E_UNIT_0808_INVALID")
    if not value:
        raise ValueError("E_UNIT_0808_INVALID")
    return Unit0808Result(key=key, value=value)
