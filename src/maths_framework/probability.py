from src.maths_framework.validation import validate_number


def normalize_weights(weights: list[float]) -> list[float]:
    """Convert non-negative weights into a probability distribution."""

    if not isinstance(weights, list):
        raise TypeError("Weights must be a list")

    if not weights:
        raise ValueError("Weights must not be empty")

    for weight in weights:
        validate_number(weight, "Weight")

        if weight < 0:
            raise ValueError("Weights must be non-negative")

    maximum = max(weights)

    if maximum == 0:
        raise ValueError("Total weight must be positive")

    scaled_weights = [
        weight / maximum for weight in weights
    ]

    total = sum(scaled_weights)

    return [
        weight / total for weight in scaled_weights
    ]