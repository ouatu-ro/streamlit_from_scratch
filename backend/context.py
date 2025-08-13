import contextvars

context_state = contextvars.ContextVar("state")
context_is_initialized = contextvars.ContextVar("is_initialized")
context_state_updated = contextvars.ContextVar("state_updated")
context_state_updated = contextvars.ContextVar("state_updated")

def get_state_updated():
    return context_state_updated.get()

def set_state_updated(state_updated):
    context_state_updated.set(state_updated)

def get_state():
    return context_state.get()

def get_is_initialized():
    return context_is_initialized.get()

def set_state(state):
    context_state.set(state)

def set_is_initialized(is_initialized):
    context_is_initialized.set(is_initialized)