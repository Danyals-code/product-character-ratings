"""Recomputes the descriptive figures of the rating data reported in the paper.

Usage:  python code/summary.py        (needs numpy and pandas)
"""
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"
ratings = pd.read_csv(DATA / "ratings.csv")
products = pd.read_csv(DATA / "products.csv")
attributes = pd.read_csv(DATA / "attributes.csv").attribute.tolist()


def krippendorff_alpha(votes, raters):
    """Nominal alpha for binary ratings without missing values; votes = number of raters who selected the attribute."""
    votes = np.asarray(votes, float).ravel()
    observed = (2 * votes * (raters - votes) / (raters - 1)).sum()
    total, ones = votes.size * raters, votes.sum()
    expected = 2 * ones * (total - ones) / (total - 1)
    return 1 - observed / expected


votes = ratings.groupby("product_id")[attributes].sum()
majority = votes >= 2
assert votes.reset_index().equals(pd.read_csv(DATA / "votes.csv"))
assert majority.astype(int).reset_index().equals(pd.read_csv(DATA / "majority_labels.csv"))

print(f"{len(products):,} products, {products.product_type.nunique()} types, {len(attributes)} attributes, {len(ratings):,} responses")
print("Attributes selected per product, by rater:")
print(ratings.set_index("rater")[attributes].sum(axis=1).groupby("rater").agg(["mean", "min", "max"]).round(2).to_string())
print(f"Krippendorff's alpha, all attributes pooled: {krippendorff_alpha(votes, 3):.3f}")
labels = majority.sum(axis=1)
print(f"Majority labels per product: mean {labels.mean():.2f}, range {labels.min()} to {labels.max()}; {int((labels == 0).sum())} products with none")
table = pd.DataFrame({"products with label": majority.sum(), "alpha": [krippendorff_alpha(votes[a], 3) for a in attributes]})
print(table.round(3).to_string())
