from enum import Enum


class ApplicationEnvironment(str, Enum):
    """Available application environments."""

    local = "local"
    prod = "prod"
    staging = "staging"
    pr = "pr"