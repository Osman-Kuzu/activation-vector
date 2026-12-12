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

This MVP computes a centroid and cosine similarity from local numeric rows; it does not load model weights.

Run the test:

```console
python test_vector.py
```

Python standard library only. No model or network access is required.

What is missing is listed in [ROADMAP.md](ROADMAP.md): activation capture adapters, labeled direction fitting, and intervention experiments.
