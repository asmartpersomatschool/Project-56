#In this assignment, you will build a Binary Subset Builder using Python. They will learn how binary numbers can act as masks to select items from a list, generate a power set, check individual bits using a bit probe, enumerate all subsets with two loops, and compare the bit difference between two numbers.
def check_bit(number: int, position: int) -> bool:
    return (number & (1 << position)) != 0
def get_subset_from_mask(items: list, mask: int) -> list:
    subset = []
    for i in range(len(items)):
        if check_bit(mask, i):
            subset.append(items[i])
    return subset
def generate_power_set(items: list) -> list:
    n = len(items)
    total_subsets = 1 << n
    power_set = []
    for mask in range(total_subsets):
        subset = get_subset_from_mask(items, mask)
        power_set.append(subset)
    return power_set
def enumerate_subsets(items: list) -> None:
    n = len(items)
    total_subsets = 1 << n
    print(f"\n--- Subset Enumeration (Total: {total_subsets}) ---")
    for mask in range(total_subsets):
        current_subset = []
        for i in range(n):
            if (mask >> i) & 1:
                current_subset.append(items[i])
        binary_repr = format(mask, f"0{n}b")
        print(f"Mask {mask:2d} ({binary_repr}): {current_subset}")
def calculate_bit_difference(num1: int, num2: int) -> int:
    xor_result = num1 ^ num2
    count = 0
    while xor_result > 0:
        count += xor_result & 1
        xor_result >>= 1
    return count
if __name__ == "__main__":
    elements = ["A", "B", "C"]
    print("=== Binary Subset Builder Demo ===")
    print(f"Original Set: {elements}")
    sample_num = 5
    bit_pos= 2
    is_set = check_bit(sample_num, bit_pos)
    print(
        f"\n[Bit Probe] Is bit at index {bit_pos} of {sample_num} (binary {bin(sample_num)}) set? {is_set}"
    )
    mask = 5
    subset = get_subset_from_mask(elements, mask)
    print(f"[Mask Selection] Mask {mask} ({bin(mask)}) gives subset: {subset}")
    enumerate_subsets(elements)
    a, b = 5, 2
    diff = calculate_bit_difference(a, b)
    print(
        f"\n[Bit Difference] Difference between {a} ({bin(a)}) and {b} ({bin(b)}): {diff} bit(s)"
    )