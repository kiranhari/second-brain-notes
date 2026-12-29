-- Transactional outbox pattern (Chapter 7, section 7.4.3 / Figure 7.28)
-- ProfileService writes both tables in ONE database transaction, so either both
-- rows land or neither does -- that's the atomicity the pattern actually buys you.
-- A separate message relay process (or a Kafka Connect source connector) later
-- polls ProfileEvents and publishes each row to Kafka, independently of this transaction.

CREATE TABLE profiles (
    profile_id      BIGINT PRIMARY KEY,
    customer_id     BIGINT NOT NULL,
    display_name    VARCHAR(255) NOT NULL,
    email           VARCHAR(255) NOT NULL,
    updated_at      TIMESTAMP NOT NULL DEFAULT now()
);

CREATE TABLE profile_events (
    event_id        BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    profile_id      BIGINT NOT NULL REFERENCES profiles(profile_id),
    event_type      VARCHAR(64) NOT NULL,       -- e.g. 'ProfileUpdated'
    payload         JSONB NOT NULL,             -- the event body to publish to Kafka
    created_at      TIMESTAMP NOT NULL DEFAULT now(),
    published_at    TIMESTAMP NULL              -- set by the relay once published; NULL = pending
);

-- Index the relay's poll query: "give me unpublished events, oldest first"
CREATE INDEX idx_profile_events_pending ON profile_events (created_at) WHERE published_at IS NULL;

-- Example of the single transaction ProfileService runs on a profile update:
--
-- BEGIN;
--   UPDATE profiles
--     SET display_name = 'Jane A. Doe', updated_at = now()
--     WHERE profile_id = 42;
--
--   INSERT INTO profile_events (profile_id, event_type, payload)
--     VALUES (42, 'ProfileUpdated', '{"profileId":42,"displayName":"Jane A. Doe"}');
-- COMMIT;
--
-- The relay then runs (repeatedly, e.g. every few hundred ms, or via CDC on this table):
--
-- SELECT event_id, profile_id, event_type, payload
--   FROM profile_events
--   WHERE published_at IS NULL
--   ORDER BY created_at
--   LIMIT 100;
--
-- ...publishes each row to Kafka, then on success:
--
-- UPDATE profile_events SET published_at = now() WHERE event_id = ANY(:published_ids);
--
-- shortcut: this polling design can hot-spot the primary DB under high write volume;
-- the book itself recommends log-based CDC (e.g. Debezium, or a Kafka Connect source
-- connector) reading this table instead of a custom polling loop once that becomes a problem.
