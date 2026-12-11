## Approach

Run Dijkstra from city 1 and carry three extra values per city: the number of cheapest routes, and the minimum and maximum number of flights among them. When a city is settled its values are final, because all prices are positive and every predecessor on a cheapest route is settled earlier. Relaxing a flight `v → u` with a strictly smaller price overwrites `u`'s values with `v`'s (counts copied, flight numbers plus one); an equal price merges them (counts added modulo `10^9+7`, min/max combined). Stale queue entries are skipped so each city is expanded once.

## Complexity Analysis

- **Time Complexity:** O((n + m) log m)
- **Space Complexity:** O(n + m)
