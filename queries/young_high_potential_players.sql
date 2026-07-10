SELECT
    name,
    age,
    team,
    primary_position,
    overall,
    potential,
    potential_gap
FROM players
WHERE is_young_player = 1
ORDER BY potential DESC, potential_gap DESC
LIMIT 10;