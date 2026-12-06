def pythagorean_tree_stats(depth=6):
    total_squares = (2 ** (depth + 1)) - 1
    print(f"depth: {depth}, total squares: {total_squares}")

pythagorean_tree_stats(6)