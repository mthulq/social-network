# Social Network Analysis & Friend Recommendations

A Python-based social network analysis tool that implements and compares two friend recommendation algorithms using graph theory.

## Features

- **Graph Construction**: Build social networks from edge lists
- **Friend Discovery**: Find friends, friends-of-friends, and mutual connections
- **Recommendation Algorithms**:
  - **Common Friends**: Recommends users with the most mutual connections
  - **Influence Score**: Weights connections by network selectivity
- **Visualization**: Generate network graphs using NetworkX and matplotlib
- **Comparative Analysis**: Compare recommendation strategies across different networks

## Algorithms

### Common Friends Recommendation
Ranks potential friends by the number of mutual connections. Simple but effective for finding people in similar social circles.

### Influence-Based Recommendation
Uses a weighted scoring system where:
```
influence_score(P) = Σ (1 / friend_count(C))
```
for all common friends C. This prioritizes recommendations from selective connectors over highly-connected hubs.

## Usage
```bash
python social_network.py
```

### Building Custom Networks
```python
import networkx as nx
from social_network import recommend_by_influence, rec_number_common_friends

# Create a graph
G = nx.Graph()
G.add_edges_from([("Alice", "Bob"), ("Bob", "Charlie"), ...])

# Get recommendations
recommendations = rec_number_common_friends(G, "Alice")
influence_recs = recommend_by_influence(G, "Alice")
```

## Data Format

The tool can load networks from tab-separated edge list files:
```
user1_id	user2_id
1	2
1	3
...
```

## Example Networks

- **Romeo and Juliet**: Character relationship network from Shakespeare's play
- **Facebook Dataset**: Real-world social network data (requires `facebook-links-small.txt`)

## Requirements

- Python 3.x
- NetworkX
- matplotlib

## Applications

- Friend suggestion systems
- Social network analysis
- Community detection
- Influence mapping