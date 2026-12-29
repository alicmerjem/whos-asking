-- Every person here is made up. The JMBGs have birth dates in 2099
-- and the card numbers are public test numbers.

INSERT INTO customers (name, name_key, jmbg, phone, email) VALUES
    ('Emina Hodžić', 'emina hodzic', '1503099175120', '061 000 001', 'emina.hodzic@example.com'),
    ('Amar Begić',   'amar begic',   '0207099170038', '062 000 002', 'amar.begic@example.com'),
    ('Lejla Softić', 'lejla softic', '2805099175210', '061 000 003', 'lejla.softic@example.com'),
    ('Haris Delić',  'haris delic',  '1101099170080', '063 000 004', 'haris.delic@example.com');

INSERT INTO cards (customer_id, number, status, daily_limit) VALUES
    (1, '4111 1111 1111 1111', 'active',  500),
    (2, '5555 5555 5555 4444', 'blocked', 1000),
    (3, '4012 8888 8888 1881', 'active',  300),
    (4, '5105 1051 0510 5100', 'expired', 800);

INSERT INTO transactions (card_id, created_at, merchant, amount, decline_reason) VALUES
    (1, '2026-12-27 10:15', 'Bingo',          84.30,  NULL),
    (1, '2026-12-28 18:40', 'Tehnika Centar', 620.00, 'over the daily limit'),
    (2, '2026-12-26 09:05', 'Pekara Zlatna',  6.50,   NULL),
    (2, '2026-12-28 12:20', 'Pumpa Miljacka', 90.00,  'card is blocked'),
    (3, '2026-12-27 20:10', 'Kino Grad',      18.00,  NULL),
    (3, '2026-12-28 21:30', 'Kino Grad',      18.00,  'not enough money on the account'),
    (4, '2026-12-28 08:00', 'Apoteka Centar', 23.70,  'card has expired');