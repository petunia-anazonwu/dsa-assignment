import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from q1 import KnightsTourBacktracking, KnightsTourLasVegas

def run_tests():
    print("--- Running Verification Tests ---")
    success_bt, board_bt = KnightsTourBacktracking((0, 0))
    assert len(board_bt) == 8 and isinstance(success_bt, bool)
    
    success_lv, board_lv = KnightsTourLasVegas((0, 0))
    assert len(board_lv) == 8 and isinstance(success_lv, bool)
    print("[SUCCESS] All functional structural asserts passed setup validation!")

if __name__ == "__main__":
    run_tests()
