"""Estimate review usage across completed pull requests."""

def average_review_minutes(durations):
    """Return the average duration of all completed reviews in minutes."""
    return sum(durations) / len(durations)


def longest_review_minutes(durations):
    """Return the longest completed review duration in minutes."""
    return max(durations, default=0.0)
