CREATE TABLE customers(
customer_id SERIAL PRIMARY KEY,
name VARCHAR(100) NOT NULL,
email VARCHAR(100) UNIQUE NOT NULL,
password_hash TEXT NOT NULL,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE accounts(
account_id SERIAL PRIMARY KEY,
customer_id INT NOT NULL,
FOREIGN KEY(customer_id) 
REFERENCES customers(customer_id),
balance NUMERIC(12,2) NOT NULL DEFAULT 0 CHECK (balance >= 0),
account_type  VARCHAR(20) NOT NULL ,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


CREATE TABLE transactions(
transaction_id SERIAL PRIMARY KEY,
account_id INT NOT NULL,
FOREIGN KEY(account_id)
REFERENCES accounts(account_id),
transaction_type VARCHAR(20) NOT NULL CHECK (transaction_type IN('Deposit', 'Withdrawl')),
amount DECIMAL(12,2) NOT NULL CHECK(amount > 0),
transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP);