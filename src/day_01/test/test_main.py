import pytest
from src.day_01.part_1.main import process_instruction

def test_process_left():
    starting_position: int = 50
    expected_position: int = 49
    instruction: str = "L1"
    result_position: int = process_instruction(instruction, starting_position)
    assert result_position == expected_position, f"Expected position {expected_position}, but got {result_position}"

def test_process_right():
    starting_position: int = 50
    expected_position: int = 51
    instruction: str = "R1"
    result_position: int = process_instruction(instruction, starting_position)
    assert result_position == expected_position, f"Expected position {expected_position}, but got {result_position}"

def test_process_edge_case_99():
    starting_position: int = 99
    expected_position: int = 0
    instruction: str = "R1"
    result_position: int = process_instruction(instruction, starting_position)
    assert result_position == expected_position, f"Expected position {expected_position}, but got {result_position}"

def test_process_edge_case_0():
    starting_position: int = 0
    expected_position: int = 99
    instruction: str = "L1"
    result_position: int = process_instruction(instruction, starting_position)
    assert result_position == expected_position, f"Expected position {expected_position}, but got {result_position}"
