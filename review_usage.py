"""Estimate review usage across completed pull requests."""

def average_review_minutes(durations):
    """Return the average duration of all completed reviews in minutes."""
    return sum(durations) / len(durations)
