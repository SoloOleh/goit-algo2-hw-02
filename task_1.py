from typing import Tuple, List


def find_min_max(numbers: List[float]) -> Tuple[float, float]:
    if not numbers:
        raise ValueError("Array cannot be empty.")

    def compute_min_and_max_in_range(
        start_index: int, end_index: int
    ) -> Tuple[float, float]:

        if start_index == end_index:
            value = numbers[start_index]
            return value, value

        if end_index == start_index + 1:
            first_value = numbers[start_index]
            second_value = numbers[end_index]
            return (
                (first_value, second_value)
                if first_value <= second_value
                else (second_value, first_value)
            )

        middle_index = (start_index + end_index) // 2

        left_min, left_max = compute_min_and_max_in_range(start_index, middle_index)
        right_min, right_max = compute_min_and_max_in_range(middle_index + 1, end_index)

        overall_min = min(left_min, right_min)
        overall_max = max(left_max, right_max)
        return overall_min, overall_max

    return compute_min_and_max_in_range(0, len(numbers) - 1)


print(find_min_max([2, -5, 7, 3, 0, 9, -1]))
