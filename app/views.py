from django.shortcuts import render, redirect
from .models import Question, Attempt
from .ai.rl_agent import RLAgent
from django.db.models import Avg, Count
import os
from .ai.recommender import recommend_topics
import matplotlib.pyplot as plt
import io, base64
from django.http import HttpResponse
from .ai.clustering import recommend_cluster_topics
from .ai.clustering import visualize_clusters


agent = RLAgent()

def home(request):
    return render(request, "home.html")

def cluster_visual(request):
    img_name = visualize_clusters()
    return render(request, "cluster_visual.html", {"img_name": img_name})

def clustering_recommendations(request):

    topics = recommend_cluster_topics(user_id=1)
    return render(request, "cluster_recommend.html", {"topics": topics})

def start_quiz(request):
    # choose a random starting question
    q = Question.objects.order_by("?").first()
    request.session['question_id'] = q.id
    return redirect('quiz')

def quiz(request):
    qid = request.session.get('question_id')
    if not qid:
        return redirect('start_quiz')
    question = Question.objects.get(id=qid)
    return render(request, "quiz.html", {'question': question})

def submit(request):
    if request.method != 'POST':
        return redirect('quiz')
    qid = request.session.get('question_id')
    question = Question.objects.get(id=qid)
    selected = request.POST.get('option')
    is_correct = (selected == question.correct_option)

    # Save attempt (user_id = 1 for demo)
    Attempt.objects.create(question=question, user_id=1, is_correct=is_correct)

    # compute accuracy for user 1
    attempts = Attempt.objects.filter(user_id=1)
    correct = attempts.filter(is_correct=True).count()
    total = attempts.count()
    accuracy = correct / total if total > 0 else 0.0

    # RL decide next question difficulty
    state = agent.get_state(accuracy)
    action = agent.choose_action(state)

    if action == "easy":
        rng = (0.0, 0.33)
    elif action == "medium":
        rng = (0.34, 0.66)
    else:
        rng = (0.67, 1.0)

    next_q = Question.objects.filter(difficulty__gte=rng[0], difficulty__lte=rng[1]).order_by("?").first()
    if not next_q:
        # fallback to random if no question in range
        next_q = Question.objects.order_by("?").first()

    reward = 1 if is_correct else -1
    next_state = agent.get_state(accuracy)
    agent.update(state, action, reward, next_state)

    request.session['question_id'] = next_q.id
    return redirect('quiz')
def view_q_table(request):
    q_table = agent.get_q_table()
    return render(request, "q_table.html", {'q_table': q_table})

def recommendations(request):
    topics = recommend_topics(user_id=1)
    return render(request, 'recommendations.html', {'topics': topics})

def dashboard(request):
    # gather stats for user_id=1
    attempts = Attempt.objects.filter(user_id=1).order_by('timestamp')
    total = attempts.count()
    correct = attempts.filter(is_correct=True).count()
    accuracy_percent = round((correct / total * 100) if total > 0 else 0, 1)

    # Make a simple cumulative accuracy plot
    xs = []
    ys = []
    c = 0
    for i, a in enumerate(attempts, start=1):
        if a.is_correct:
            c += 1
        xs.append(i)
        ys.append(c / i * 100)

    # save plot to static/accuracy_plot.png
    import os
    static_dir = os.path.join(os.path.dirname(__file__), 'static')
    os.makedirs(static_dir, exist_ok=True)
    plot_path = os.path.join(static_dir, 'accuracy_plot.png')

    if xs:
        plt.figure(figsize=(6,3))
        plt.plot(xs, ys, marker='o')
        plt.ylim(0,100)
        plt.xlabel('Attempt #')
        plt.ylabel('Accuracy (%)')
        plt.title('Cumulative Accuracy Over Time')
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(plot_path)
        plt.close()
    else:
        # If no attempts, create placeholder empty image
        plt.figure(figsize=(6,3))
        plt.text(0.5,0.5,"No data", ha='center')
        plt.axis('off')
        plt.savefig(plot_path)
        plt.close()

    return render(request, 'dashboard.html', {'total': total, 'accuracy': accuracy_percent})