-- Initial analytical core. Future schema changes should use numbered migrations.
CREATE TABLE IF NOT EXISTS teams (team_id VARCHAR PRIMARY KEY, team_name VARCHAR NOT NULL);
CREATE TABLE IF NOT EXISTS players (player_id VARCHAR PRIMARY KEY, team_id VARCHAR NOT NULL, player_name VARCHAR NOT NULL);
CREATE TABLE IF NOT EXISTS games (game_id VARCHAR PRIMARY KEY, season VARCHAR, home_team_id VARCHAR, away_team_id VARCHAR, is_synthetic INTEGER);
CREATE TABLE IF NOT EXISTS events (event_id VARCHAR PRIMARY KEY, game_id VARCHAR, sequence INTEGER, period INTEGER, period_clock_ms BIGINT, elapsed_ms BIGINT, offense_team_id VARCHAR, defense_team_id VARCHAR, event_type VARCHAR, player_id VARCHAR, points INTEGER, possession_ends INTEGER);
CREATE TABLE IF NOT EXISTS shots (shot_id VARCHAR PRIMARY KEY, event_id VARCHAR, game_id VARCHAR, team_id VARCHAR, player_id VARCHAR, x_ft DOUBLE, y_ft DOUBLE, made INTEGER, shot_value INTEGER, points INTEGER);
CREATE TABLE IF NOT EXISTS tracking (frame_id VARCHAR, event_id VARCHAR, timestamp_ms BIGINT, entity_id VARCHAR, team_id VARCHAR, x_ft DOUBLE, y_ft DOUBLE, confidence DOUBLE);
CREATE TABLE IF NOT EXISTS data_sources (source_id VARCHAR PRIMARY KEY, permission VARCHAR NOT NULL, can_redistribute BOOLEAN NOT NULL, description VARCHAR);
CREATE TABLE IF NOT EXISTS ingestion_runs (run_id VARCHAR PRIMARY KEY, source_id VARCHAR, imported_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, status VARCHAR, detail VARCHAR);
