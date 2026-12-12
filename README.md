Concept-vector experiments need a small reproducible baseline before they depend on a model runtime.

# activation-vector

Run the local demo:

```console
python vector.py vectors.csv
```

Output from that run:

```text
centroid: 0.50,0.50
self-similarity: 1.00
```

## How it works

The input file holds one comma-separated numeric vector per row. The program averages each column to find the centroid, then prints that vector and its cosine similarity with itself. This gives a small baseline for vector experiments using saved numbers, without loading a model runtime.

Run the test:

```console
python test_vector.py
```

Python standard library only. No model or network access is required.

Further work is tracked in [ROADMAP.md](ROADMAP.md).
