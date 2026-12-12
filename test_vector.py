import runpy


module = runpy.run_path("vector.py")
center = module["centroid"]([[1.0, 0.0], [0.0, 1.0]])
assert center == [0.5, 0.5]
assert round(module["cosine"](center, center), 6) == 1.0
print("vector test passed")
