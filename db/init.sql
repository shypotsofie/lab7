CREATE TABLE IF NOT EXISTS students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    group_name VARCHAR(20) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL
);

INSERT INTO students (name, group_name, email)
VALUES
    ('Anna Kovalenko', 'KN-31', 'anna@example.com'),
    ('Bohdan Melnyk', 'KN-32', 'bohdan@example.com'),
    ('Iryna Shevchenko', 'KN-31', 'iryna@example.com'),
    ('Olena Koval', 'KN-33', 'olena@example.com')
ON CONFLICT (email) DO NOTHING;
