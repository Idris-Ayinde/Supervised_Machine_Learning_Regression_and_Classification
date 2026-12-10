# Machine Learning

Notes and experiments from what I'm currently learning about machine learning, neural networks, and large language models.

## Contents

### [`machine_learning_specialization/`](machine_learning_specialization/)

My worked notebooks from the Machine Learning Specialization (DeepLearning.AI / Stanford), annotated with my own notes. Each folder is a course section and the notebooks are numbered in lesson order.

- **[1. Introduction to machine learning](machine_learning_specialization/1_Introduction_to_machine_learning/):** univariate linear regression built from scratch: the model, the squared-error cost function, and gradient descent.
- **[2. Regression with multiple input variables](machine_learning_specialization/2_Regression_with_multi_input_vars/):** NumPy vectors and matrices, indexing and slicing, and why vectorized operations like `np.dot` are faster than loops.

### [`vector_imaging/`](vector_imaging/)

An experiment with pretrained GloVe word embeddings: it projects word vectors to 2D with PCA to show related words landing close together, and explains how this relates to the embedding layer of an LLM.

## Setup

```bash
pip install -r requirements.txt
pip install numpy jupyter ipywidgets ipympl   # for the notebooks
jupyter lab
```

Run each notebook from its own folder, since the helper modules and plot style are loaded by relative path.
