# concrete-quantity-calculator

How much cement, sand and aggregate for a given volume of concrete? This works it out with the usual site method: take the wet volume, multiply by the dry volume factor (1.54), add wastage, and split by the mix ratio (M20 is 1 : 1.5 : 3, and so on).

```python
from concrete import quantities, volume_slab

quantities(volume_slab(5, 4, 0.15), "M20", wastage_pct=5)
```

It also has helpers for slab, column and circular member volumes. `python demo.py` shows a worked slab and `python -m unittest discover` runs the tests.

Nominal mixes are for small and ordinary work. For structural design use a mix design and the engineer's specification, and check local practice for the dry factor and bag volume.

MIT licensed.
