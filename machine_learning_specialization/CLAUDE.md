# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Personal study notebooks for the (Coursera/DeepLearning.AI) Machine Learning Specialization. It lives inside a larger git repo rooted one level up (`../`, "Notes and experiments from what I'm currently learning about machine learning"), which also holds a GloVe embeddings script, `requirements.txt` and `.gitignore`. There is no build, lint, or test setup: the work is Jupyter notebooks run cell by cell.

Folders are numbered by course week/topic (`1_Introduction_to_machine_learning`, `2_Regression_with_multi_input_vars`, ...), and notebooks within them are numbered in lesson order (`1_linear_regression.ipynb`, `2_cost_function.ipynb`, ...). Follow that numbering when adding new material. Notebooks are the user's own annotated versions of the course labs: comments explain concepts in the user's words (occasionally in French), so preserve them when editing.

## Running

```bash
pip install -r ../requirements.txt   # gensim, matplotlib, scikit-learn
pip install numpy jupyter ipywidgets ipympl   # also needed by the notebooks, not listed in requirements.txt
jupyter lab
```

Run notebooks with their own folder as the working directory: helpers are imported as sibling modules (`from lab_utils_uni import ...`) and `lab_utils_common.py` calls `plt.style.use('./deeplearning.mplstyle')` with a relative path at import time.

To run a notebook headless (e.g. to check it executes): `jupyter nbconvert --to notebook --execute --inplace <notebook>.ipynb` from inside its folder. Notebooks using `%matplotlib widget` (interactive plots via ipympl) are meant to be run interactively.

## Structure of the labs

- `lab_utils_common.py`: shared course helpers: the `dl*` color palette and reference implementations of `compute_cost` / `compute_gradient` (loop and matrix versions).
- `lab_utils_uni.py`: plotting helpers for univariate linear regression (`plt_intuition`, `plt_stationary`, the `plt_update_onclick` class, `soup_bowl`, `plt_contour_wgrad`, `plt_divergence`, `plt_gradients`). Depends on `lab_utils_common` and `ipywidgets`.
- These helpers are course-provided support code; the notebooks themselves re-implement the core math (model output, cost, gradient descent) by hand as the learning exercise. When helping, keep the from-scratch implementations rather than swapping them for library calls.
- `1_Introduction_to_machine_learning/data.txt`: headerless CSV of housing data (size in sq ft, bedrooms, price).
- `images/`: figures embedded in notebook markdown cells.
