# voronoi-pkg

A small Python package for generating and plotting 2D Voronoi diagrams inside a rectangle. Each cell contains the locations closest to its corresponding input point.

## Run the examples

From the repository folder, install the dependencies and open `main.ipynb` in Jupyter:

```bash
python -m pip install numpy scipy matplotlib notebook
jupyter notebook main.ipynb
```

The notebook shows three examples: four fixed points, fifteen reproducible random points, and five points in a larger area.

## Use the package

From the repository folder:

```python
import matplotlib.pyplot as plt
from voronoi_pkg import generate_voronoi, plot_voronoi

points = [[2, 3], [7, 2], [5, 8], [8, 7]]
bounds = (0, 0, 10, 10)

cells = generate_voronoi(points, bounds)
plot_voronoi(points, cells, bounds)
plt.show()
```

Pass distinct `(x, y)` points strictly inside `bounds`, given as `(xmin, ymin, xmax, ymax)`. The default bounds are `(0, 0, 10, 10)`.

`generate_voronoi()` returns one array of polygon vertices per input point, in input order. It reflects the points across each side of the rectangle so the outer cells stop at its edges. `plot_voronoi()` draws the polygons and original points and returns a Matplotlib `Axes`.

## License

Copyright 2026 Roman Kurdupel. This project is licensed under the [Apache License 2.0](LICENSE).
