\# Task 7: Query Optimization and N+1 Problem



\## 1. Introduction



This task demonstrates the Django N+1 query problem and how to optimize database queries using Django ORM.



The purpose is to reduce the number of database queries when retrieving documents together with their authors, categories, and tags.



\## 2. Unoptimized Query



The unoptimized endpoint is:



`/documents/unoptimized/`



In this version, documents are retrieved first. Then Django makes additional database queries for each document to retrieve its author, category, and tags.



This creates the N+1 query problem because many database queries are executed.



\*\*Result:\*\*

\- Total documents: 100

\- Database queries: 301



\## 3. Optimized Query



The optimized endpoint is:



`/documents/optimized/`



To reduce database queries, Django ORM optimization methods were used:



\- `select\_related()` retrieves related author and category data using SQL joins.

\- `prefetch\_related()` retrieves tags using a separate query and reuses the results.



\*\*Result:\*\*

\- Total documents: 100

\- Database queries: 2



\## 4. Performance Comparison



| Version | Documents | Database Queries |

|---|---:|---:|

| Unoptimized | 100 | 301 |

| Optimized | 100 | 2 |



The optimized version reduced the number of database queries by approximately 99.3%.



\## 5. Conclusion



This task demonstrates how the N+1 query problem affects database performance and how Django ORM methods such as `select\_related()` and `prefetch\_related()` can reduce unnecessary database queries.



The optimized endpoint retrieves the same number of documents using only 2 queries instead of 301. This makes database access more efficient.



\## 6. Evidence



The screenshots below show the query counts for both endpoints:



\- `evidence/unoptimized.png` — Unoptimized endpoint showing 301 queries.

\- `evidence/optimized.png` — Optimized endpoint showing 2 queries.

