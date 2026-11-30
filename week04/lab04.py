"""Collection processing exercises."""


def find_common_elements(list1, list2):
    """Return distinct values present in both lists."""
    return list(set(list1) & set(list2))


def find_user_by_name(users, name):
    """Return the first user whose name matches, or None."""
    return next((user for user in users if user["name"] == name), None)


def get_list_of_even_numbers(numbers):
    """Return even numbers in their original order."""
    return [number for number in numbers if number % 2 == 0]
