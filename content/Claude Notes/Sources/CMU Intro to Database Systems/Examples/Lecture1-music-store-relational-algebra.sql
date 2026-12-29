-- Lecture 1 worked example: the lecture's own "music store" (Spotify/iTunes clone) schema
-- Built directly from the relational-algebra examples walked through at ~54:00-1:13:50
-- (artist/album modeling, many-to-many cross-reference table, select/project/join operators).
-- Runnable in any standard SQL engine (tested against PostgreSQL / SQLite syntax).

-- ============================================================
-- 1. SCHEMA: artist / album / artist_album (the many-to-many fix)
-- ============================================================
-- The lecture's flat-file version assumed one artist per album (a bad assumption --
-- mixtapes and collaborations break it). The fix: a cross-reference table.

CREATE TABLE artist (
    id    INTEGER PRIMARY KEY,         -- synthetic/surrogate key (lecture ~53:00)
    name  TEXT NOT NULL                -- natural key candidate, but NOT unique in the real world
);

CREATE TABLE album (
    id    INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    year  INTEGER
);

-- Cross-reference ("junction") table: models the many-to-many artist<->album relationship
-- that a single foreign-key column on album cannot represent (lecture ~54:40-55:40).
CREATE TABLE artist_album (
    artist_id INTEGER NOT NULL REFERENCES artist(id),
    album_id  INTEGER NOT NULL REFERENCES album(id),
    PRIMARY KEY (artist_id, album_id)   -- composite primary key (lecture ~57:45)
);

-- ============================================================
-- 2. SAMPLE DATA
-- ============================================================
INSERT INTO artist (id, name) VALUES
    (1, 'Wu-Tang Clan'),
    (2, 'GZA'),
    (3, 'RZA'),
    (4, 'Notorious B.I.G.');

INSERT INTO album (id, title, year) VALUES
    (1, 'Enter the Wu-Tang (36 Chambers)', 1993),
    (2, 'Liquid Swords', 1995),      -- GZA solo album
    (3, 'Wu-Tang Forever', 1997);    -- group album with guest verses -> many artists

INSERT INTO artist_album (artist_id, album_id) VALUES
    (1, 1),   -- Wu-Tang Clan on Enter the Wu-Tang
    (2, 2),   -- GZA solo
    (1, 3),   -- Wu-Tang Clan on Wu-Tang Forever
    (2, 3),   -- GZA also credited on Wu-Tang Forever
    (3, 3);   -- RZA also credited on Wu-Tang Forever

-- ============================================================
-- 3. RELATIONAL ALGEBRA -> SQL, side by side (lecture ~1:01:23-1:12:30)
-- ============================================================

-- SELECT (sigma): "the year GZA went solo" -- filter tuples by a predicate.
--   Relational algebra: sigma_{name='GZA'}(artist)
SELECT * FROM artist WHERE name = 'GZA';

-- PROJECTION (pi): keep/reorder/derive only the attributes you want.
--   Relational algebra: pi_{title}(sigma_{year=1995}(album))
SELECT title FROM album WHERE year = 1995;

-- PROJECTION with a derived value (lecture's R/S example: "b - 100"):
--   pi_{id, year-1990 AS years_since_1990}(album)
SELECT id, year - 1990 AS years_since_1990 FROM album;

-- NATURAL JOIN equivalent (lecture explicitly says: prefer an explicit join predicate
-- over a natural join, because natural join silently infers the match columns):
--   artist JOIN artist_album JOIN album, explicit predicate version
SELECT ar.name, al.title, al.year
FROM artist ar
JOIN artist_album aa ON ar.id = aa.artist_id
JOIN album al        ON al.id = aa.album_id
ORDER BY al.title, ar.name;

-- CARTESIAN PRODUCT (every artist paired with every album -- the "noisy" result
-- the lecture warns against at ~1:10:59, shown here only to contrast with the join above):
SELECT ar.name, al.title
FROM artist ar, album al;   -- equivalent to CROSS JOIN

-- "For a given album, give me all the artists on it" -- the actual query that motivated
-- introducing the cross-reference table in the first place:
SELECT al.title, ar.name
FROM album al
JOIN artist_album aa ON al.id = aa.album_id
JOIN artist ar        ON ar.id = aa.artist_id
WHERE al.title = 'Wu-Tang Forever';

-- UNION / INTERSECT / EXCEPT require identical attributes on both sides (lecture ~1:09:06):
SELECT name FROM artist WHERE id IN (1, 2)
UNION
SELECT name FROM artist WHERE id IN (2, 3);   -- GZA appears once, not twice (set semantics)

-- Query-ordering matters for performance (lecture's closing point, ~1:12:39-1:13:50):
-- filter first, then join, rather than join-then-filter on huge tables.
-- "Bad" order (conceptually -- the optimizer would normally fix this for you):
SELECT ar.name, al.title
FROM artist ar
JOIN artist_album aa ON ar.id = aa.artist_id
JOIN album al        ON al.id = aa.album_id
WHERE al.year = 1997;

-- "Better" order -- filter album down to 1997 first, then join against the much smaller result:
SELECT ar.name, al.title
FROM (SELECT * FROM album WHERE year = 1997) al
JOIN artist_album aa ON al.id = aa.album_id
JOIN artist ar        ON ar.id = aa.artist_id;

-- ============================================================
-- shortcut: no indexes, no FK-delete behavior (ON DELETE CASCADE/RESTRICT) declared --
-- this file is illustrating relational algebra/SQL correspondence only, not production schema design.
-- ============================================================
