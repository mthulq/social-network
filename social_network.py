# social_network.py

"""
Social Network Analysis and Friend Recommendation System

Analyzes social network graphs to provide friend recommendations based on:
- Common friends (mutual connections)
- Influence scores (weighted by friend network sizes)

Built with NetworkX for graph operations and matplotlib for visualization.
"""

import utils  # noqa: F401
import networkx as nx
import matplotlib.pyplot as plt


def get_practice_graph():
    """
    Build and return a simple practice graph for testing.
    
    Returns:
        NetworkX Graph object with sample nodes and edges
    """
    practice_graph = nx.Graph()

    practice_graph.add_edge("A", "B")
    practice_graph.add_edge("A", "C")
    practice_graph.add_edge("B", "C")
    practice_graph.add_edge("B", "D")
    practice_graph.add_edge("C", "D")
    practice_graph.add_edge("C", "F")
    practice_graph.add_edge("D", "F")
    practice_graph.add_edge("D", "E")

    return practice_graph


def draw_practice_graph(graph):
    """Draw the practice graph to the screen."""
    nx.draw_networkx(graph)
    plt.show()


def get_romeo_and_juliet_graph():
    """
    Build and return a graph representing character relationships
    in Romeo and Juliet.
    
    Returns:
        NetworkX Graph object with character nodes and relationship edges
    """
    rj = nx.Graph()

    rj.add_edge("Nurse", "Juliet")
    rj.add_edge("Juliet", "Tybalt")
    rj.add_edge("Juliet", "Romeo")
    rj.add_edge("Juliet", "Friar Laurence")
    rj.add_edge("Juliet", "Capulet")
    rj.add_edge("Tybalt", "Capulet")
    rj.add_edge("Friar Laurence", "Romeo")
    rj.add_edge("Romeo", "Benvolio")
    rj.add_edge("Romeo", "Montague")
    rj.add_edge("Romeo", "Mercutio")
    rj.add_edge("Capulet", "Escalus")
    rj.add_edge("Capulet", "Paris")
    rj.add_edge("Benvolio", "Montague")
    rj.add_edge("Escalus", "Mercutio")
    rj.add_edge("Escalus", "Montague")
    rj.add_edge("Escalus", "Paris")
    rj.add_edge("Mercutio", "Paris")

    return rj


def draw_rj(graph):
    """Draw the Romeo and Juliet graph to screen and save as PDF."""
    nx.draw_networkx(graph)
    plt.savefig("romeo-and-juliet.pdf")
    plt.show()


def friends(graph, user):
    """
    Get the direct friends of a user.
    
    Args:
        graph: NetworkX Graph object
        user: Node identifier (string or int)
        
    Returns:
        Set of the user's immediate friends
    """
    return set(graph.neighbors(user))


def friends_of_friends(graph, user):
    """
    Find friends of friends (second-degree connections) for a user.

    Args:
        graph: NetworkX Graph object
        user: Node identifier

    Returns:
        Set of friends of friends, excluding the user and their direct friends
    """
    friends_of_friends = set()

    for friend in friends(graph, user):
        for friend_of_friend in friends(graph, friend):
            if (friend_of_friend != user and
                    friend_of_friend not in friends(graph, user)):
                friends_of_friends.add(friend_of_friend)
                
    return friends_of_friends


def common_friends(graph, user1, user2):
    """
    Find mutual friends between two users.

    Args:
        graph: NetworkX Graph object
        user1: First user's node identifier
        user2: Second user's node identifier

    Returns:
        Set of friends common to both users
    """
    user1_friends = friends(graph, user1)
    user2_friends = friends(graph, user2)

    return user1_friends.intersection(user2_friends)


def number_of_common_friends_map(graph, user):
    """
    Map each second-degree connection to their number of mutual friends
    with the user.

    Args:
        graph: NetworkX Graph object
        user: Node identifier

    Returns:
        Dictionary mapping person -> count of common friends with user.
        Only includes people with at least one common friend who are not
        the user or their direct friends.
    """
    friend_map = {}

    for friend_of_friend in friends_of_friends(graph, user):
        friend_map[friend_of_friend] = len(
            common_friends(graph, user, friend_of_friend))
            
    return friend_map


def number_map_to_sorted_list(map_with_number_vals):
    """
    Convert a number-valued dictionary to a sorted list of keys.
    
    Keys are sorted by their values (descending), with ties broken by
    natural sort order of keys (ascending).

    Args:
        map_with_number_vals: Dictionary with numeric values

    Returns:
        List of keys sorted by values (highest first), then by key
    """
    items = list(map_with_number_vals.items())

    def sort_key(x):
        return (-x[1], x[0])
        
    items.sort(key=sort_key)
    return [x[0] for x in items]


def rec_number_common_friends(graph, user):
    """
    Recommend friends based on number of mutual connections.

    Args:
        graph: NetworkX Graph object
        user: Node identifier

    Returns:
        Sorted list of friend recommendations. Users with more common
        friends appear first. Ties are broken by natural sort order.
    """
    common_friends_map = number_of_common_friends_map(graph, user)
    return number_map_to_sorted_list(common_friends_map)


def influence_map(graph, user):
    """
    Calculate influence scores for potential friend recommendations.
    
    Influence score for a person P with respect to user U is:
    sum over all common friends C of (1 / number of friends of C)
    
    This weights common friends by how selective they are - a common
    friend with few connections contributes more to the influence score.

    Args:
        graph: NetworkX Graph object
        user: Node identifier

    Returns:
        Dictionary mapping person -> influence score. Only includes
        people with at least one common friend who are not the user
        or their direct friends.
    """
    influence_map_dict = {}

    for friend_of_friend in friends_of_friends(graph, user):
        score = 0
        for common_friend in common_friends(graph, user, friend_of_friend):
            score += (1 / len(friends(graph, common_friend)))
        influence_map_dict[friend_of_friend] = score
        
    return influence_map_dict


def recommend_by_influence(graph, user):
    """
    Recommend friends based on influence scores.

    Args:
        graph: NetworkX Graph object
        user: Node identifier

    Returns:
        Sorted list of friend recommendations. Users with higher
        influence scores appear first. Ties are broken by natural sort order.
    """
    infl_map = influence_map(graph, user)
    return number_map_to_sorted_list(infl_map)


def get_facebook_graph():
    """
    Load and return a Facebook social network graph from data file.
    
    Reads from 'facebook-links-small.txt' with tab-separated node pairs.
    
    Returns:
        NetworkX Graph object with Facebook network data
    """
    facebook = nx.Graph()

    file = open("facebook-links-small.txt")
    for line in file:
        nodes = line.split("\t")
        facebook.add_edge(int(nodes[0]), int(nodes[1]))
    file.close()

    return facebook


def main():
    """Main execution function for testing and analysis."""
    
    # Uncomment to visualize practice graph
    # practice_graph = get_practice_graph()
    # draw_practice_graph(practice_graph)

    # Romeo and Juliet network analysis
    rj = get_romeo_and_juliet_graph()
    
    # Uncomment to visualize and save Romeo & Juliet graph
    # draw_rj(rj)

    print("Romeo and Juliet Network Analysis:")
    print()

    unchanged_recs = []
    changed_recs = []

    for person in rj.nodes():
        if recommend_by_influence(
                rj, person) == rec_number_common_friends(rj, person):
            unchanged_recs.append(person)
        else:
            changed_recs.append(person)

    print("Unchanged Recommendations:", sorted(unchanged_recs))
    print("Changed Recommendations:", sorted(changed_recs))
    print()

    # Facebook network analysis
    facebook = get_facebook_graph()

    print("Facebook Network Analysis:")
    print()
    print("Common Friends Recommendations:")
    for user_id in sorted(facebook.nodes()):
        if user_id % 1000 == 0:
            print(f"{user_id}: {rec_number_common_friends(facebook, user_id)[:10]}")

    print()
    print("Influence-Based Recommendations:")
    for user_id in sorted(facebook.nodes()):
        if user_id % 1000 == 0:
            print(f"{user_id}: {recommend_by_influence(facebook, user_id)[:10]}")

    print()
    print("Recommendation Algorithm Comparison:")
    unchanged_facebook_recs = []
    changed_facebook_recs = []

    for user_id in facebook.nodes():
        if user_id % 1000 == 0:
            if (recommend_by_influence(facebook, user_id)[:10] == 
                    rec_number_common_friends(facebook, user_id)[:10]):
                unchanged_facebook_recs.append(user_id)
            else:
                changed_facebook_recs.append(user_id)

    print(f"Same recommendations: {len(unchanged_facebook_recs)}")
    print(f"Different recommendations: {len(changed_facebook_recs)}")


if __name__ == "__main__":
    main()
