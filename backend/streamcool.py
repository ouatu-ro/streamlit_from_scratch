from context import get_state, get_is_initialized, get_state_updated


def slider(label, min_value=0, max_value=0, value: int=0, key=None) -> int:
    if key is None:
        key = label

    if not get_is_initialized():
        get_state()[key] = {
            "type": "slider",
            "label": label,
            "min_value": min_value,
            "max_value": max_value,
            "value": value
        }
        get_state_updated()[key] = get_state()[key]
        return value
    else:
        get_state_updated()[key] = get_state()[key]
        return get_state()[key]["value"]

def button(label, key=None):
    if key is None:
        key = label
    if not get_is_initialized():
        get_state()[key] = {
            "type": "button",
            "label": label,
            "clicked": False
        }
        get_state_updated()[key] = get_state()[key]
        return False
    else:
        get_state_updated()[key] = get_state()[key]
        return get_state()[key]["clicked"]
    

def write(text, key=None):
    if key is None:
        key = text

    get_state()[key] = {
            "type": "text",
            "text": text
        }
    get_state_updated()[key] = get_state()[key]

    return text
