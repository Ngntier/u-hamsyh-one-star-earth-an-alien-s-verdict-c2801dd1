import os


def main():
    review = (
        "The hotel advertised ocean views, but the ocean was three bus rides "
        "away and the bus smelled of warm milk. I asked for a refund and was "
        "told to leave a review instead, so here it is: one star, and I will "
        "not be re-entering the atmosphere."
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(review)


if __name__ == "__main__":
    main()
