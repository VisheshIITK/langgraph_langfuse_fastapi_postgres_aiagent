import tomllib

def get_config(file_path: str) -> dict:
    with open(f"{file_path}", "rb") as f:
        all_config = tomllib.load(f)

    return all_config