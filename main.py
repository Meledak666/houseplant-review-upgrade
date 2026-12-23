"""Your Houseplant Writes Your Performance Review — upgrade."""

REVIEW = (
    "Review: Meets expectations. Watered me 4 times since March, "
    "promoted the plastic fern twice, and still introduces me "
    "as 'the easy one.'"
)


def review_line() -> str:
    return REVIEW


def main() -> None:
    print(review_line())


if __name__ == "__main__":
    main()
