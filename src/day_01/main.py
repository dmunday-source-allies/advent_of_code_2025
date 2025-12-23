import argparse

def read_input_file(input_file: str) -> list[str]:
    if not input_file:
        raise ValueError("Input file path is required")

    with open(input_file, 'r') as file:
        passcode_steps = file.readlines()
    return passcode_steps

def process_instruction(instruction: str, starting_position: int) -> int:
    ending_position = starting_position
    if instruction.startswith("L"):
        ending_position = (starting_position - int(instruction[1:])) % 100
    elif instruction.startswith("R"):
        ending_position = (starting_position + int(instruction[1:])) % 100
    return ending_position

def main(input_file: str):
    passcode_steps = read_input_file(input_file)
    
    starting_position = 50
    zero_count = 0
    for step in passcode_steps:
        position = process_instruction(step.strip(), starting_position)
        if position == 0:
            zero_count += 1
        starting_position = position

    print(f"Number of times the position was 0: {zero_count}")

def entrypoint():
    parser = argparse.ArgumentParser(description='Day 1 of Advent of Code 2025')
    parser.add_argument('--input', help='Input file path')
    args = parser.parse_args()
    main(args.input)

if __name__ == "__main__":
    entrypoint()