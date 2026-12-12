import argparse
import math


def centroid(rows):
    if not rows:
        raise ValueError("rows must not be empty")
    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise ValueError("rows must have equal width")
    return [sum(row[index] for row in rows) / len(rows) for index in range(width)]


def cosine(left, right):
    left_norm = math.sqrt(sum(value * value for value in left))
    right_norm = math.sqrt(sum(value * value for value in right))
    if not left_norm or not right_norm:
        raise ValueError("zero vector")
    return sum(a * b for a, b in zip(left, right)) / (left_norm * right_norm)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("path")
    args = parser.parse_args()
    rows = []
    with open(args.path, encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                rows.append([float(value) for value in line.split(",")])
    center = centroid(rows)
    print("centroid: " + ",".join("{:.2f}".format(value) for value in center))
    print("self-similarity: {:.2f}".format(cosine(center, center)))


if __name__ == "__main__":
    main()
