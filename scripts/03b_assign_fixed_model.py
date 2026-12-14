# -*- coding: utf-8 -*-
"""
Step 2b: Track B topic assignment for the final corpus with the fitted topic
solution retained (manuscript Section 3.2).

The Track B topic solution (K* = 15) was fitted by 03_topic_modeling.py on the
corpus before the Ameca subset was collected through the YouTube Data API.
For the final corpus, comments already in the modeled corpus keep their topic;
comments not previously present are assigned to the topic with the nearest
centroid (cosine) in the all-MiniLM-L6-v2 embedding space.

Inputs : output/youtube_clean.csv            (final corpus, 02_preprocess_youtube.py)
         output/trackB_doc_topics_fitted.csv (doc, topic of the fitted solution)
Output : output/trackB_doc_topics.csv        (doc, topic; used by steps 4-6)
"""
from pathlib import Path
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"
fit = pd.read_csv(OUT / "trackB_doc_topics_fitted.csv")
yt = pd.read_csv(OUT / "youtube_clean.csv")
docs = yt["comment"].tolist()

model = SentenceTransformer("all-MiniLM-L6-v2")
ef = model.encode(fit["doc"].tolist(), batch_size=64, normalize_embeddings=True)
cent = np.vstack([ef[fit["topic"].values == t].mean(0) for t in sorted(fit["topic"].unique())])
cent /= np.linalg.norm(cent, axis=1, keepdims=True)

known = dict(zip(fit["doc"], fit["topic"]))
topic = np.array([known.get(d, -1) for d in docs])
new = topic == -1
if new.any():
    en = model.encode([d for d, m in zip(docs, new) if m], batch_size=64, normalize_embeddings=True)
    topic[new] = (en @ cent.T).argmax(1)
pd.DataFrame({"doc": docs, "topic": topic}).to_csv(OUT / "trackB_doc_topics.csv", index=False, encoding="utf-8-sig")
print(f"final corpus {len(docs)}: retained {int((~new).sum())}, newly assigned {int(new.sum())}")
