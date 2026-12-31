import json

def parser(path: str) -> dict | None:
    try:
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except OSError as e:
        print(f"Error: Unable to read configuration file '{path}': {e}")
        return None
    valid_lines = [
        line for line in lines
        if not line.strip().startswith("#")
    ]
    try:
        config = json.loads("".join(valid_lines))
    except json.JSONDecodeError as e:
        print("Invalid JSON content:", e)
        return None
    if not isinstance(config, dict):
        print("Config file must contain a JSON object")
        return None
    
    return config

def validate_int(config: dict, key: str, default: int, minimum: int) -> None:
    value = config.get(key, None)
    if value is None:
        print(f"Warning: {key} is missing")
        config[key] = default

    elif not isinstance(value, int) or isinstance(value, bool):
        print(f"Warning: invalid data type for {key}")
        config[key] = default

    elif value < minimum:
        print(f"Warning: {key} can not be less than {minimum}")
        config[key] = default


def validate_str(config: dict, key: str, default: str) -> None:
    value = config.get(key, None)
    if value is None:
        print(f"Warning: {key} is missing")
        config[key] = default

    elif not isinstance(value, str):
        print(f"Warning: invalid data type for {key}")
        config[key] = default

    elif not value.strip():
        print(f"Warning: {key} can not be empty")
        config[key] = default

def create_default_level(index):
    return {"level": index, "width": 15, "height": 15, "max_time":120}

def validate_levels(config):
    levels = config.get("levels", None)
    if levels is None:
        print(f"Warning: levels are missing")
        config["levels"] = [
            create_default_level(i) for i in range(1, 11)
        ]
        return None
    
    elif not isinstance(levels, list):
        print("Warning: invalid data type for levels")
        config["levels"] = [
            create_default_level(i) for i in range(1, 11)
        ]
        return None

    elif not levels:
        print("Warning: levels can not be empty")
        config["levels"] = [
            create_default_level(i) for i in range(1, 11)
        ]
        return None

    level_keys = {"level",
            "width",
            "height",
            "max_time"
        }

    for j, level in enumerate(levels, start=1):
        if not isinstance(level, dict):
            print(f"Warning: invalid data type for element {j} in levels")
            config["levels"][j - 1] = create_default_level(j)
            continue

        validate_int(level, "level", j, 1)
        if j != level["level"] :
            print("Warning: The level number does not match its position")
            level["level"] = j
        validate_int(level, "width", 15, 15)
        validate_int(level, "height", 15, 15)
        validate_int(level, "max_time", 120, 60)
        for key in list(level):
            if key not in level_keys:
                level.pop(key)
    if len(config["levels"]) < 10:
        print(f"Warning: there are only {len(config['levels'])} levels defined")
        for k in range(len(config["levels"]) + 1, 11):
            config["levels"].append(create_default_level(k))

def validate_config(config: dict) -> dict:
    config_keys = {"highscore_filename",
                    "lives",
                    "points_per_pacgum",
                    "points_per_super_pacgum",
                    "points_per_ghost",
                    "seed", "levels"
                    }

    validate_str(config, "highscore_filename", "scores")
    validate_int(config, "lives", 3, 1)
    validate_int(config, "points_per_pacgum", 10, 1)
    validate_int(config, "points_per_super_pacgum", 50, 1)
    validate_int(config, "points_per_ghost", 200, 1)
    validate_int(config, "seed", 42, 1)
    validate_levels(config)
    for key in list(config):
        if key not in config_keys:
            config.pop(key)

    return config

if __name__ == "__main__":

    configuration = parser("./config.json")
    if configuration is not None:
        print(validate_config(configuration))