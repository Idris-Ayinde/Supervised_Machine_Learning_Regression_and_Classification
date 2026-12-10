# Machine Learning

Notes and experiments from what I'm currently learning about machine learning, neural networks, and large language models.

## Word embeddings: `vector_imaging/`

Loads pretrained [GloVe](https://nlp.stanford.edu/projects/glove/) word embeddings (50-dimensional, trained on Wikipedia + Gigaword), where words used in similar contexts get similar vectors. It prints one word's vector, then uses PCA to reduce a few words to 2D and plots them. Related words (king/queen, man/woman, computer/keyboard) land close together.

![GloVe word vectors projected to 2D with PCA](vector_imaging/vector_imaging_plot.png)

**How this relates to LLMs:** an LLM's first layer is the same idea, an embedding table that maps each token to a learned vector. The difference is that GloVe gives each word one fixed vector, while an LLM passes those vectors through transformer layers, so a token's final representation depends on its context ("bank" of a river vs. a bank).

## Running

```bash
pip install -r requirements.txt
python vector_imaging/vector_imaging.py
```

The first run downloads the GloVe model (about 66 MB) through `gensim`.
