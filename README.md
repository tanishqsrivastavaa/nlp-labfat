<div align="center">

# 🗣️ nlp-labfat

**NLP lab exercises — tokenization to NER, the classic NLTK pipeline.**

Hands-on implementations of core NLP techniques: POS tagging, stemming, lemmatization, chunk parsing, and named entity recognition.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![NLTK](https://img.shields.io/badge/Lib-NLTK-green?logo=python&logoColor=white)

</div>

---

## 📖 About

A collection of lab exercises covering the foundations of classical NLP — each file is a self-contained technique you can read and run independently.

## 🧩 Exercises

| File | Technique |
|---|---|
| `codes/freq_stemming.py` | Frequency-based stemming |
| `codes/para_stopwords_lemm.py` | Stopword removal + lemmatization |
| `codes/nltk_pos_tagging.py` | POS tagging with NLTK |
| `codes/regex_pos_tagging.py` | Regex-based POS tagger |
| `codes/pos_tag_max_ent.py` | Maximum-entropy POS tagging |
| `codes/training_pos_brown_corpus.py` | Training a tagger on the Brown Corpus |
| `codes/regex_parser.py` | Regex chunk parsing |
| `codes/deep_parser.py` | Deeper parse structures |
| `codes/NER.py` | Named Entity Recognition |

## 🚀 Run

Requires [`uv`](https://docs.astral.sh/uv/).

```sh
git clone https://github.com/tanishqsrivastavaa/nlp-labfat.git
cd nlp-labfat
uv sync
uv run main.py    # downloads required NLTK corpora on first run
```

Then run any individual exercise:

```sh
uv run python codes/NER.py
```
