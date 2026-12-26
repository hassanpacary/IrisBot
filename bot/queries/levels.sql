-- name: create_table_levels
CREATE TABLE IF NOT EXISTS levels (
    guild INTEGER NOT NULL,
    user INTEGER NOT NULL,
    xp INTEGER DEFAULT 0,
    level INTEGER DEFAULT 0,
    next_level INTEGER DEFAULT 50,
    PRIMARY KEY (guild, user)
                                  );

-- name: insert_user
INSERT INTO levels (guild, user)
VALUES (?, ?);

-- name: fetch_one
SELECT user,
       xp,
       level,
       next_level
FROM levels
WHERE guild = ?
  AND user = ?;

-- name: update_xp
UPDATE levels
SET xp = ?
WHERE guild = ?
  AND user = ?;

-- name: update_level
UPDATE levels
SET xp = ?,
    level = ?,
    next_level = ?
WHERE guild = ?
  AND user = ?

-- name: fetch_leaderboard
SELECT user,
xp,
level,
next_level
FROM levels
WHERE guild = ?
ORDER BY level DESC, xp DESC