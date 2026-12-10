
-- Analyze query performance before creating an index
EXPLAIN
SELECT *
FROM documents
WHERE category_id = 1;


-- Create an index on category_id
CREATE INDEX idx_documents_category_id
ON documents(category_id);


-- Analyze query performance after creating an index
EXPLAIN
SELECT *
FROM documents
WHERE category_id = 1;
