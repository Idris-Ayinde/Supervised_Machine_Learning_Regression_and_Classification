# Loads pretrained GloVe word embeddings, where each word is a 50-number vector
# and words used in similar contexts get similar vectors. It prints one vector,
# then uses PCA to squash a few words down to 2D and plots them, so related
# words (king/queen, apple/banana) appear close together.
#
# Relation to LLMs: an LLM's first layer is the same idea, an embedding table that
# maps each token to a learned vector (often thousands of dimensions). The
# difference is that GloVe gives each word one fixed vector, while an LLM then
# passes those vectors through its transformer layers, so a token's final
# representation depends on the surrounding context ("bank" of a river vs. a bank).

# %%
import gensim.downloader as api
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

# 50-dimensional GloVe word vectors trained on Wikipedia + Gigaword
model = api.load("glove-wiki-gigaword-50")

# %%
print(model["computer"])  # Example: Get the vector for the word "computer"

# %%
# Project the 50-dimensional vectors down to 2D so they can be plotted
words = ["king", "queen", "man", "woman", "computer", "keyboard", "apple", "banana"]
points = PCA(n_components=2).fit_transform([model[w] for w in words])

plt.scatter(points[:, 0], points[:, 1])
for word, (x, y) in zip(words, points):
    plt.annotate(word, (x, y))
plt.title("GloVe word vectors (PCA to 2D)")
plt.show()

# %%
