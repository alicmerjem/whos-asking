CREATE TABLE customers (
    id       INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name     TEXT NOT NULL,
    name_key TEXT NOT NULL, -- the name as the detectors compare it: 'emina hodzic'
    jmbg     CHAR(13) NOT NULL UNIQUE,
    phone    TEXT NOT NULL,
    email    TEXT NOT NULL
);

CREATE TABLE cards (
    id          INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers (id),
    number      TEXT NOT NULL UNIQUE,
    status      TEXT NOT NULL CHECK (status IN ('active', 'blocked', 'expired')),
    daily_limit NUMERIC(10, 2) NOT NULL
);

CREATE TABLE transactions (
    id             INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    card_id        INTEGER NOT NULL REFERENCES cards (id),
    created_at     TIMESTAMP NOT NULL,
    merchant       TEXT NOT NULL,
    amount         NUMERIC(10, 2) NOT NULL,
    decline_reason TEXT -- NULL means the payment went through
);