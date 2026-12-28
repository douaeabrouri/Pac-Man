import json

def parser(path: str) -> dict:
    with open(path, "r")  as f:
        config = json.load(f)
        # print(config)
    return config

parser("./config.json")