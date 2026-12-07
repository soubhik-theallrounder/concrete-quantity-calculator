from concrete import quantities, volume_slab

slab = volume_slab(5.0, 4.0, 0.15)   # a 5 m x 4 m slab, 150 mm thick
q = quantities(slab, "M20", wastage_pct=5)
print(f"Slab volume: {slab:.2f} m3")
print(f"Cement: {q['cement_bags']:.0f} bags, sand: {q['sand_m3']:.2f} m3, aggregate: {q['aggregate_m3']:.2f} m3")
