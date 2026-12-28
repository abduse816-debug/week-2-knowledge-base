# Query Optimization Report

## Results

The two document views displayed 10 documents.

| Implementation       | Query count |
| -------------------- | ----------: |
| Without optimization |          31 |
| With optimization    |           2 |

## Why the count changed

The original view fetched documents, then accessed each
document's author, category, and tags. This caused repeated
database queries.

The optimized view used select_related() for authors and
categories. It used prefetch_related() to retrieve the tags
for all displayed documents together.

The query count fell from 31 to 2, saving 29 queries.

## Measurement

The views were measured using Django's CaptureQueriesContext
while rendering the document list.
