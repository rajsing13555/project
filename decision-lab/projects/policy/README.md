# Support answers with evidence

**Artificial Intelligence** · TF-IDF retrieval · Abstention

When should a support assistant decline to answer an unfamiliar question?

## Method and assumptions

Search eight fictional store policies with character n-grams. Return a verbatim answer and its policy ID only when the cosine score meets the threshold. Evaluate 16 answerable queries and eight unrelated requests.

## Results

Moving the similarity threshold from 30% to 60% removes six wrong answers on this test set. The cost is seven extra escalations, including one answerable query.

| Similarity threshold (%) | Correct answers | Wrong answers | Escalations |
| --- | --- | --- | --- |
| 0 | 16.0 | 7.0 | 1.0 |
| 10 | 16.0 | 7.0 | 1.0 |
| 20 | 16.0 | 6.0 | 2.0 |
| 30 | 16.0 | 6.0 | 2.0 |
| 40 | 16.0 | 4.0 | 4.0 |
| 50 | 16.0 | 1.0 | 7.0 |
| 60 | 15.0 | 0.0 | 9.0 |
| 70 | 9.0 | 0.0 | 15.0 |
| 80 | 2.0 | 0.0 | 22.0 |
| 90 | 0.0 | 0.0 | 24.0 |

## Decision rule

Inspect false answers first. Escalate uncertain questions to a person and expand the evaluation set with real paraphrases before accepting a threshold.

## Limitations

This is a local retrieval assistant. Lexical similarity misses negation and synonyms. The small hand-written benchmark is a demonstration, not a production safety guarantee.

## Reproduce

From the decision-lab directory after installing [dependencies](../../requirements.txt), run

    python lab.py policy

[Model](model.py) · [Scenario settings](case.json) · [CSV](results.csv) · [Portfolio](../../README.md)
