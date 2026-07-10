SELECT
    team,
    ROUND(AVG(overall), 2) AS average_overall,
    COUNT(*) AS player_count
FROM players
GROUP BY team
HAVING COUNT(*) >= 15
ORDER BY average_overall DESC
LIMIT 10;