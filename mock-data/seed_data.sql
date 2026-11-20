BEGIN;

INSERT INTO roles (name)
VALUES ('admin'), ('user')
ON CONFLICT (name) DO NOTHING;

INSERT INTO users (username, email, is_active, role_id)
SELECT sample.username, sample.email, sample.is_active, roles.id
FROM (
    VALUES
        ('alice_admin', 'alice.admin@example.com', true, 'admin'),
        ('bob_user', 'bob.user@example.com', true, 'user'),
        ('carol_user', 'carol.user@example.com', true, 'user'),
        ('david_user', 'david.user@example.com', true, 'user'),
        ('emma_user', 'emma.user@example.com', false, 'user'),
        ('frank_user', 'frank.user@example.com', true, 'user'),
        ('grace_user', 'grace.user@example.com', true, 'user'),
        ('henry_user', 'henry.user@example.com', false, 'user'),
        ('isabel_user', 'isabel.user@example.com', true, 'user'),
        ('jack_user', 'jack.user@example.com', true, 'user')
) AS sample(username, email, is_active, role_name)
JOIN roles ON roles.name = sample.role_name
ON CONFLICT (username) DO NOTHING;

COMMIT;
