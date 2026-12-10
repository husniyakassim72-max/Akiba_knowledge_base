
-- =========================================
-- AKIBA KNOWLEDGE BASE
-- SEED DATA
-- =========================================

-- 1. INSERT 5 USERS
INSERT INTO users (username, email, password_hash) VALUES
('hana', 'hana@example.com', 'hash_hana'),
('abel', 'abel@example.com', 'hash_abel'),
('sara', 'sara@example.com', 'hash_sara'),
('marta', 'marta@example.com', 'hash_marta'),
('dawit', 'dawit@example.com', 'hash_dawit');


-- 2. INSERT 5 CATEGORIES
INSERT INTO categories (name, description) VALUES
('Python', 'Python programming tutorials'),
('Django', 'Django web development'),
('PostgreSQL', 'Database learning materials'),
('API Development', 'API design and development'),
('Software Engineering', 'Software development concepts');


-- 3. INSERT 10 TAGS
INSERT INTO tags (name) VALUES
('python'),
('django'),
('database'),
('beginner'),
('testing'),
('authentication'),
('api'),
('sql'),
('backend'),
('security');


-- 4. INSERT 20 DOCUMENTS
INSERT INTO documents
(title, content, user_id, category_id, is_published)
SELECT
    data.title,
    data.content,
    users.id,
    categories.id,
    data.is_published
FROM (
    VALUES
    ('Python Variables', 'Introduction to Python variables.', 'hana', 'Python', TRUE),
    ('Python Data Types', 'Learn Python data types.', 'abel', 'Python', TRUE),
    ('Python Loops', 'Learn for loops and while loops.', 'sara', 'Python', TRUE),
    ('Python Functions', 'Learn how to create functions.', 'marta', 'Python', TRUE),
    ('Python Lists', 'Introduction to Python lists.', 'dawit', 'Python', TRUE),

    ('Django Introduction', 'Introduction to Django framework.', 'hana', 'Django', TRUE),
    ('Django Models', 'Learn Django database models.', 'abel', 'Django', TRUE),
    ('Django Views', 'Learn Django views.', 'sara', 'Django', TRUE),
    ('Django Authentication', 'User authentication in Django.', 'marta', 'Django', TRUE),

    ('PostgreSQL Basics', 'Introduction to PostgreSQL.', 'dawit', 'PostgreSQL', TRUE),
    ('SQL SELECT', 'Learn the SQL SELECT statement.', 'hana', 'PostgreSQL', TRUE),
    ('SQL JOIN', 'Learn SQL joins.', 'abel', 'PostgreSQL', TRUE),
    ('Database Relationships', 'Learn database relationships.', 'sara', 'PostgreSQL', TRUE),

    ('REST API Introduction', 'Introduction to REST APIs.', 'marta', 'API Development', TRUE),
    ('API Authentication', 'Learn API authentication.', 'dawit', 'API Development', TRUE),
    ('API Testing', 'Learn how to test APIs.', 'hana', 'API Development', TRUE),

    ('Software Testing Basics', 'Introduction to software testing.', 'abel', 'Software Engineering', TRUE),
    ('Clean Code', 'Principles of writing clean code.', 'sara', 'Software Engineering', TRUE),
    ('Software Security', 'Introduction to software security.', 'marta', 'Software Engineering', TRUE),
    ('Backend Development', 'Introduction to backend development.', 'dawit', 'Software Engineering', FALSE)
) AS data(title, content, username, category_name, is_published)
JOIN users ON users.username = data.username
JOIN categories ON categories.name = data.category_name;


-- 5. INSERT DOCUMENT-TAG RELATIONSHIPS
INSERT INTO document_tags (document_id, tag_id)
SELECT documents.id, tags.id
FROM (
    VALUES
    ('Python Variables', 'python'),
    ('Python Variables', 'beginner'),
    ('Python Data Types', 'python'),
    ('Python Data Types', 'beginner'),
    ('Python Loops', 'python'),
    ('Python Functions', 'python'),
    ('Python Lists', 'python'),

    ('Django Introduction', 'django'),
    ('Django Introduction', 'backend'),
    ('Django Models', 'django'),
    ('Django Models', 'database'),
    ('Django Views', 'django'),
    ('Django Authentication', 'django'),
    ('Django Authentication', 'authentication'),
    ('Django Authentication', 'security'),

    ('PostgreSQL Basics', 'database'),
    ('PostgreSQL Basics', 'sql'),
    ('SQL SELECT', 'sql'),
    ('SQL SELECT', 'database'),
    ('SQL JOIN', 'sql'),
    ('SQL JOIN', 'database'),
    ('Database Relationships', 'database'),

    ('REST API Introduction', 'api'),
    ('REST API Introduction', 'backend'),
    ('API Authentication', 'api'),
    ('API Authentication', 'authentication'),
    ('API Authentication', 'security'),
    ('API Testing', 'api'),
    ('API Testing', 'testing'),

    ('Software Testing Basics', 'testing'),
    ('Clean Code', 'beginner'),
    ('Software Security', 'security'),
    ('Backend Development', 'backend')
) AS mapping(document_title, tag_name)
JOIN documents ON documents.title = mapping.document_title
JOIN tags ON tags.name = mapping.tag_name;
