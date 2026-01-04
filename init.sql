CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    balance DECIMAL(12,2) DEFAULT 0.00
);

CREATE TABLE credit_apps (
    id SERIAL PRIMARY KEY,
    username TEXT,
    amount DECIMAL(12,2),
    status TEXT DEFAULT 'pending'
);

INSERT INTO users (username, balance) VALUES ('User1', 1250.50), ('User2', 50000.00);