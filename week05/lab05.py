"""Functions for safely processing user records."""


def calculate_average_age(users):
    """Return the mean of numeric ages, or 0.0 if none are valid."""
    ages = [user["age"] for user in users if isinstance(user, dict)
            and isinstance(user.get("age"), (int, float))
            and not isinstance(user.get("age"), bool)]
    return sum(ages) / len(ages) if ages else 0.0


def get_active_user_emails(users):
    """Return emails for active users that have an email field."""
    return [user["email"] for user in users if isinstance(user, dict)
            and user.get("is_active") and "email" in user]
