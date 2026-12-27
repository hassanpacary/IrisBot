-- name: create_table_guilds
CREATE TABLE IF NOT EXISTS guilds (
    guild INTEGER PRIMARY KEY,
    ch_welcome INTEGER DEFAULT -1,
    ch_goodbye INTEGER DEFAULT -1,
    ch_logs INTEGER DEFAULT -1,
    ch_quotes INTEGER DEFAULT -1,
    ch_deals INTEGER DEFAULT -1,
    quote_reset_day INTEGER DEFAULT 1,
    quote_reset_hours INTEGER DEFAULT 18,
    quote_reset_minutes INTEGER DEFAULT 0,
    quote_reaction VARCHAR(255) DEFAULT '📸',
    quote_role INTEGER DEFAULT -1,
    purge_amount INTEGER DEFAULT 25,
    itad_country VARCHAR(2) DEFAULT 'FR',
    itad_filter VARCHAR(255) DEFAULT 'N4IgxgrgLiBcoFsCWA7OBmdAaECCGAHnAIwAMpAvjgGYA2eA5nCAHIg5QCeADgKZwBtYgF0cAZyi88CAAq8ATmDiJUcABykc+IrDKVxk6QGEA9hBQx4uVbvKbchOCgi1aVEGIAWJ7mMHoAVix0AHYsADZiLGJw4QogA;sort:-time',
    xp_random INTEGER DEFAULT 5,
    xp_multiplier INTEGER DEFAULT 25,
    leaderboard_page_size INTEGER DEFAULT 10,
    color_min_level INTEGER DEFAULT 3,
    color_position INTEGER DEFAULT 1
                                  );

-- name: insert_guild
INSERT OR IGNORE INTO guilds (guild)
VALUES (?);

-- name: fetch_one
SELECT guild,
       ch_welcome,
       ch_goodbye,
       ch_logs,
       ch_quotes,
       ch_deals,
       quote_reset_day,
       quote_reset_hours,
       quote_reset_minutes,
       quote_reaction,
       quote_role,
       purge_amount,
       itad_country,
       itad_filter,
       xp_random,
       xp_multiplier,
       leaderboard_page_size,
       color_min_level,
       color_position
FROM guilds
WHERE guild = ?;

-- name: fetch_guilds_deals
SELECT guild,
       ch_deals,
       itad_country,
       itad_filter
FROM guilds
WHERE ch_deals > -1;

-- name: fetch_guilds_quotes
SELECT guild,
       ch_quotes,
       quote_role
FROM guilds
WHERE ch_quotes > -1;

-- name: update_guild
UPDATE guilds
SET ch_welcome = :ch_welcome,
    ch_goodbye = :ch_goodbye,
    ch_logs = :ch_logs,
    ch_quotes = :ch_quotes,
    ch_deals = :ch_deals,
    quote_reset_day = :quote_reset_day,
    quote_reset_hours = :quote_reset_hours,
    quote_reset_minutes = :quote_reset_minutes,
    quote_reaction = :quote_reaction,
    quote_role = :quote_role,
    purge_amount = :purge_amount,
    itad_country = :itad_country,
    itad_filter = :itad_filter,
    xp_random = :xp_random,
    xp_multiplier = :xp_multiplier,
    leaderboard_page_size = :leaderboard_page_size,
    color_min_level = :color_min_level,
    color_position = :color_position
WHERE guild = :guild_id;
