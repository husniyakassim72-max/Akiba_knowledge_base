
-- 1. Count documents for each user
SELECT
    users.username,
    COUNT(documents.id) AS total_documents
FROM users
LEFT JOIN documents ON users.id = documents.user_id
GROUP BY users.username
ORDER BY total_documents DESC;


-- 2. Count documents for each category
SELECT
    categories.name AS category,
    COUNT(documents.id) AS total_documents
FROM categories
LEFT JOIN documents ON categories.id = documents.category_id
GROUP BY categories.name
ORDER BY total_documents DESC;


-- 3. Find the most popular tags
SELECT
    tags.name AS tag,
    COUNT(document_tags.document_id) AS usage_count
FROM tags
LEFT JOIN document_tags ON tags.id = document_tags.tag_id
GROUP BY tags.name
ORDER BY usage_count DESC;


-- 4. Find users who have more than 3 documents
SELECT
    users.username,
    COUNT(documents.id) AS total_documents
FROM users
JOIN documents ON users.id = documents.user_id
GROUP BY users.username
HAVING COUNT(documents.id) > 3;


-- 5. Count published and unpublished documents
SELECT
    is_published,
    COUNT(*) AS total
FROM documents
GROUP BY is_published;
