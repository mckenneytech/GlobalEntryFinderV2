from environs import Env


def get_env() -> Env:
    env = Env()
    env.read_env()

    return env