def safe_int_input(prompt: str, input_func = input) -> int:
    while True:
        try:
            val = int(input(prompt).strip())
            return val
        except ValueError:
            print("❌ Please enter a valid number.")

def parse_tags(raw: str) -> list:
    if not raw:
        return []
    return [r.strip() for r in raw.split(",") if r.strip()]

def yes_no_input(prompt: str, input_func = input) -> bool:
    while True:
        choice = input(prompt + " (y/n): ").lower().strip()
        if choice == "y":
            return True
        elif choice == "n":
            return False
        else:
            print("❌ Please enter a valid letter(y/n).")

def confirm_action(prompt: str, input_func = input) -> bool:
    return yes_no_input(prompt)

