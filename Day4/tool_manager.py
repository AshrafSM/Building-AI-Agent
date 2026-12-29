from tools import (
    get_current_time,
    roll_dice,
    generate_password
)

def execute_tool(user_input):

    text = user_input.lower()

    if "time" in text or "clock" in text:
        return f"The current time is {get_current_time()}"

    if "dice" in text or "die" in text:
        return f"The random dice number is {roll_dice()}"

    if "password" in text:
        return f"The secret password is {generate_password()}"

    return None
