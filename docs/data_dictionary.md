# Synthetic Data Dictionary

| Table | Grain | Key | Notes |
|---|---|---|---|
| teams | Fictional team | team_id | Demo only |
| players | Fictional player | player_id | Five per demo team |
| games | Fictional game | game_id | Not an actual NBA game |
| events | Simplified demo scoring opportunity | event_id | Not official PBP or a verified possession |
| shots | Fictional shot attempt | shot_id | Coordinates in feet |
| tracking | Fictional player position snapshot | frame_id, entity_id | Not continuous tracking |
| data_sources | Source contract | source_id | Initial provenance |
| ingestion_runs | Ingestion operation | run_id | Audit foundation |

Future: validated possessions, stints, player identities, synchronized tracking sessions, video and pose landmarks.
