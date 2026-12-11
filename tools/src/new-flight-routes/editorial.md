## Approach

Contract strongly connected components (iterative Kosaraju). If there is one component, no flights are needed. Otherwise, with `p` source components and `q` sink components in the condensation DAG, at least `max(p, q)` new flights are necessary — every source component needs a new incoming flight and every sink component a new outgoing one — and this bound is attainable. Compute a maximum matching between source and sink components linked by reachability, as a flow through the condensation DAG (super-source to sources and sinks to super-sink with capacity 1, DAG edges with infinite capacity), and decompose it into source-to-sink paths. Cycle the matched sinks to the next matched sources; pair up the remaining unmatched sinks and sources cyclically (or attach them all to the first matched pair when only one side remains). Every component lies on a path from some source to some sink, so the added edges put all components on one directed cycle through the matched pairs and strongly connect the whole graph, using exactly `max(p, q)` flights.

## Complexity Analysis

- **Time Complexity:** O(n + m) for the components, plus the flow computation on the condensation DAG
- **Space Complexity:** O(n + m)
