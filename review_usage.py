"""Estimate review usage across completed pull requests."""

def average_review_minutes(durations):
    """Return the mean duration, or zero when no reviews have completed."""
    if not durations:
        return 0.0
    return sum(durations) / len(durations)


def longest_review_minutes(durations):
    """Return the longest completed review duration in minutes."""
    return max(durations, default=0.0)


def shortest_review_minutes(durations):
    """Return the shortest completed review duration in minutes."""
    return min(durations, default=0.0)
