# app/ai/recommender.py
from sklearn.cluster import KMeans
from ..models import Question, Attempt
import numpy as np
from django.db.models import Count

def recommend_topics(user_id=1, k=3):
    # Build simple user-topic matrix (only single demo user and others via attempts)
    # For demo: recommend topics where user accuracy is low
    attempts = Attempt.objects.filter(user_id=user_id).select_related('question')
    if not attempts.exists():
        # cold start: recommend most common topics
        topics = Question.objects.values_list('topic', flat=True).distinct()[:5]
        return list(topics)

    # compute accuracy per topic
    topic_stats = {}
    for a in attempts:
        t = a.question.topic
        topic_stats.setdefault(t, {'correct':0, 'total':0})
        topic_stats[t]['total'] += 1
        if a.is_correct:
            topic_stats[t]['correct'] += 1

    # calculate accuracy and return topics sorted by ascending accuracy (need improvement)
    scores = []
    for t, s in topic_stats.items():
        acc = s['correct'] / s['total']
        scores.append((t, acc))
    scores.sort(key=lambda x: x[1])  # lowest accuracy first
    return [t for t, _ in scores][:5]
