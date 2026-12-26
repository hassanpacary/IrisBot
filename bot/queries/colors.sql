-- name: create_table_colors
CREATE TABLE IF NOT EXISTS colors (
    guild INTEGER NOT NULL,
    user INTEGER NOT NULL,
    color INTEGER DEFAULT 0,
    PRIMARY KEY (guild, user)
                                  );

-- name: insert_color
INSERT INTO colors (guild, user, color)
VALUES (?, ?, ?);

-- name: fetch_one
SELECT user,
       color
FROM colors
WHERE guild = ?
  AND user = ?;

-- name: update_color
UPDATE colors
SET color = ?
WHERE guild = ?
  AND user = ?;