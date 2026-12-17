"""Dev helper: MathFinder point-buy cost of each array (scores 7 to 18 before race).
Run: python3 tools/tools_pointbuy.py '18 13 14 10 12 8' ...
"""
import sys
C = {7: -4, 8: -2, 9: -1, 10: 0, 11: 1, 12: 2, 13: 3, 14: 5, 15: 7, 16: 10, 17: 13, 18: 17}
for a in sys.argv[1:]:
    v = [int(x) for x in a.split()]
    print(a, '=', sum(C[x] for x in v))
