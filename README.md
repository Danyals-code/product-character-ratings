# Product Character Ratings

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25776769.svg)](https://doi.org/10.5281/zenodo.25776769)

Ratings of perceived product character for **1,450 consumer products** in **29 product types**. Three industrial designers (R1, R2, R3) each rated every product by selecting from **22 character attributes**, such as *friendly*, *premium*, or *dated*.

These are the character ratings analyzed in:

> D. Sarfraz, S. Lee, U. V. U. Ismatullaev, J. Kim, A. Alimova, R. M. Karim, and K. Kim, "Measured, Asked or Embedded: Predicting Perceived Product Character with Visual Descriptors, Image–Text Similarity, and Image Embeddings," manuscript, 2026.

## Files

| File | Rows | Contents |
|---|---|---|
| `data/ratings.csv` | 4,350 | One row per product and rater. Each attribute is 1 if the rater selected it and 0 if not. |
| `data/votes.csv` | 1,450 | Number of raters (0 to 3) who selected each attribute. |
| `data/majority_labels.csv` | 1,450 | 1 if at least two of the three raters selected the attribute, otherwise 0. |
| `data/products.csv` | 1,450 | Product ID, type, name, and release year. |
| `data/attributes.csv` | 22 | Attribute, display group, definition shown to the raters, and designated opposite. |
| `code/summary.py` | | Recomputes the summary figures below. |

All files join on `product_id`. `votes.csv` and `majority_labels.csv` are derived from `ratings.csv`. The release year is that of the product version shown in the images.

## How the ratings were collected

- Raters saw the product type and nine generated views of each product (six orthographic, three perspective). The views were generated from reference photographs with Google Gemini 3 Pro Image Preview.
- They selected three to nine attributes per product, with at most one from each designated opposite pair. Definitions were available on hover.
- Each product stayed on screen for at least 10 s. Products were grouped by type and randomized within type.
- The raters were campus-based industrial designers recruited by convenience sampling, and they gave informed consent. The study was conducted in English.

## Summary

| Measure | Value |
|---|---|
| Products, types, attributes | 1,450, 29, 22 |
| Responses | 4,350 |
| Mean attributes selected per product (R1, R2, R3) | 3.5, 4.4, 3.7 |
| Krippendorff's alpha, all attributes pooled | 0.23 |
| Majority labels per product | mean 2.9, range 0 to 7 |
| Products with no majority label | 18 |

To reproduce these figures (requires Python 3 with NumPy and pandas):

```bash
python code/summary.py
```

## Notes for use

- **Agreement is low for several attributes**, especially *precise*, *timeless*, and *trendy*. Prefer vote shares or higher-agreement attributes where possible, and report agreement with any result.
- The ratings reflect three designers. They do not represent consumers in general.
- Raters judged generated views. Some views differ from the real product.
- A 0 means the attribute was not selected. It does not mean the rater judged the opposite.

## Privacy

Raters appear only as R1, R2, and R3. The codes were assigned at random. Names, usernames, timestamps, response times, and session records are not included.

## How to cite

Please cite both the dataset and the paper.

**Dataset**

> D. Sarfraz, S. Lee, U. V. U. Ismatullaev, J. Kim, A. Alimova, R. M. Karim, and K. Kim, "Product Character Ratings," version 1.0.0, Zenodo, 2026. [Dataset]. doi: [10.5281/zenodo.25776769](https://doi.org/10.5281/zenodo.25776769)

```bibtex
@misc{sarfraz2026ratings,
  author       = {Sarfraz, Danyal and Lee, Seeun and Ismatullaev, Ulugbek Vahobjon Ugli and Kim, JoungHyun and Alimova, Alina and Karim, Raja Mubashar and Kim, KwanMyung},
  title        = {Product Character Ratings},
  year         = {2026},
  version      = {1.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25776769},
  url          = {https://doi.org/10.5281/zenodo.25776769},
  note         = {Dataset}
}
```

**Paper** (publication details will be added when available)

```bibtex
@unpublished{sarfraz2026measured,
  author = {Sarfraz, Danyal and Lee, Seeun and Ismatullaev, Ulugbek Vahobjon Ugli and Kim, JoungHyun and Alimova, Alina and Karim, Raja Mubashar and Kim, KwanMyung},
  title  = {Measured, Asked or Embedded: Predicting Perceived Product Character with Visual Descriptors, Image--Text Similarity, and Image Embeddings},
  year   = {2026},
  note   = {Manuscript}
}
```

## Acknowledgment

This work was supported by the Technology Innovation Program (RS-2025-04752997, Development of Design Production Process Collision Element Prediction and Optimization Solution Technology) funded by the Ministry of Trade, Industry & Energy (MOTIE, Korea).

## License

The data are released under the [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0). Product and brand names belong to their owners and are used only to identify the products.

## Contact

- Danyal Sarfraz (first author), Department of Human-Centered Design and Technology, UNIST, Republic of Korea: [@Danyals-code](https://github.com/Danyals-code)
- KwanMyung Kim (corresponding author), Department of Human-Centered Design and Technology, UNIST, Republic of Korea: kmyung@unist.ac.kr
