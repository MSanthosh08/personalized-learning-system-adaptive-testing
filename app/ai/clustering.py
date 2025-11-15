# app/ai/clustering.py

import numpy as np
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import os
from django.conf import settings
from ..models import Question, Attempt


def generate_question_features():
    """Return question features and IDs."""
    questions = Question.objects.all()
    topics = list(questions.values_list('topic', flat=True).distinct())
    topic_to_id = {topic: i for i, topic in enumerate(topics)}

    features = []
    q_ids = []
    q_topics = []

    for q in questions:
        features.append([q.difficulty, topic_to_id[q.topic]])
        q_ids.append(q.id)
        q_topics.append(q.topic)

    return np.array(features), q_ids, topics, q_topics


def perform_clustering(n_clusters=4):
    """Apply K-Means clustering."""
    features, q_ids, topics, q_topics = generate_question_features()
    if len(features) < n_clusters:
        n_clusters = max(1, len(features))

    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    labels = kmeans.fit_predict(features)

    cluster_map = {q_ids[i]: int(labels[i]) for i in range(len(q_ids))}
    return cluster_map, kmeans, topics, features, labels, q_topics


def visualize_clusters():
    """Generate a scatter plot of question clusters."""
    cluster_map, kmeans, topics, features, labels, q_topics = perform_clustering()

    plt.figure(figsize=(7, 6))
    scatter = plt.scatter(
        features[:, 1],     # topic encoded ID
        features[:, 0],     # difficulty
        c=labels,
        cmap='viridis',
        s=80
    )

    # axis labels
    plt.xlabel("Topic ID")
    plt.ylabel("Difficulty Level")
    plt.title("Question Clustering Visualization (K-Means)")

    # colorbar
    plt.colorbar(scatter, label="Cluster ID")

    # Save image to static folder
    save_path = os.path.join(settings.BASE_DIR, "app/static/cluster_plot.png")
    plt.savefig(save_path)
    plt.close()

    return "cluster_plot.png"


def user_cluster_profile(user_id=1):
    cluster_map, _, _, _, _, _ = perform_clustering()
    attempts = Attempt.objects.filter(user_id=user_id)

    cluster_stats = {}

    for att in attempts:
        cl = cluster_map[att.question.id]
        if cl not in cluster_stats:
            cluster_stats[cl] = {"correct": 0, "total": 0}
        cluster_stats[cl]["total"] += 1
        if att.is_correct:
            cluster_stats[cl]["correct"] += 1

    return cluster_stats


def weakest_cluster(user_id=1):
    profile = user_cluster_profile(user_id)
    if not profile:
        return 0
    accuracies = {cl: s["correct"] / s["total"] for cl, s in profile.items()}
    return min(accuracies, key=accuracies.get)


def recommend_cluster_topics(user_id=1):
    cluster_map, _, topics, _, _, _ = perform_clustering()
    wc = weakest_cluster(user_id)
    q_ids = [qid for qid, cl in cluster_map.items() if cl == wc]
    weak_questions = Question.objects.filter(id__in=q_ids)
    return list(weak_questions.values_list("topic", flat=True).distinct())
def recommend_cluster_topics(user_id=1):
    cluster_map, _, topics, _, _, _ = perform_clustering()
    wc = weakest_cluster(user_id)
    q_ids = [qid for qid, cl in cluster_map.items() if cl == wc]
    weak_questions = Question.objects.filter(id__in=q_ids)
    return list(weak_questions.values_list("topic", flat=True).distinct())