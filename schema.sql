CREATE TABLE task (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100),
    description TEXT,
    priority VARCHAR(20),
    status VARCHAR(20),
    created_date TIMESTAMP
);