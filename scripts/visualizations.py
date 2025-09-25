import matplotlib.pyplot as plt
import numpy as np
from wordcloud import WordCloud

# WordCloud for missing skills
def plot_wordcloud(missing_skills: set, output_file: str):
    text = ' '.join(missing_skills)
    wc = WordCloud(width=800, height=400, background_color='white').generate(text)
    plt.figure(figsize=(10, 5))
    plt.imshow(wc, interpolation='bilinear')
    plt.axis('off')
    plt.savefig(output_file)
    plt.close()

# Bar chart for top missing vs matched skills counts
def plot_skill_gap_bar_chart(missing_skills: dict, matched_skills: dict, output_file: str):
    labels = list(matched_skills.keys())[:10] + list(missing_skills.keys())[:10]
    matched_vals = list(matched_skills.values())[:10]
    missing_vals = list(missing_skills.values())[:10]

    x = np.arange(len(labels)//2)
    width = 0.35

    fig, ax = plt.subplots(figsize=(12,6))
    ax.bar(x - width/2, matched_vals, width, label='Matched')
    ax.bar(x + width/2, missing_vals, width, label='Missing')
    ax.set_xticks(x)
    ax.set_xticklabels(list(matched_skills.keys())[:10], rotation=45, ha='right')
    ax.set_ylabel('Counts')
    ax.set_title('Top Matched vs Missing Skills')
    ax.legend()
    plt.tight_layout()
    plt.savefig(output_file)
    plt.close()

# Radar chart for resume vs JD skill coverage normalized 0-100%
def plot_radar_chart(categories: list, resume_scores: list, jd_scores: list, output_file: str):
    N = len(categories)

    angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
    resume_scores += resume_scores[:1]
    jd_scores += jd_scores[:1]
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
    ax.plot(angles, resume_scores, label='Resume', color='b', linewidth=2)
    ax.fill(angles, resume_scores, 'b', alpha=0.25)
    ax.plot(angles, jd_scores, label='Job Description', color='r', linewidth=2)
    ax.fill(angles, jd_scores, 'r', alpha=0.25)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories, fontsize=9)
    ax.set_yticklabels([])
    ax.set_ylim(0, 100)
    ax.set_title('Resume vs JD Skill Coverage (%)')
    ax.legend(loc='upper right', bbox_to_anchor=(1.2, 1.1))
    plt.savefig(output_file)
    plt.close()

# Progress bar plot for skill match % and semantic score
def plot_progress_bar(score, label, output_file):
    fig, ax = plt.subplots(figsize=(6, 1.5))
    ax.barh([0], [score], color='green', height=0.6)
    ax.set_xlim(0, 100)
    ax.set_yticks([])
    ax.set_title(f"{label}: {score:.1f}%")
    for i, v in enumerate([score]):
        ax.text(v + 1, i, f"{v:.1f}%", color='black', fontweight='bold')
    plt.tight_layout()
    plt.savefig(output_file)
    plt.close()

# Trend graph for scores over multiple resumes (career tracking)
def plot_trend_graph(scores_list, labels, output_file):
    plt.figure(figsize=(10, 5))
    for i, scores in enumerate(scores_list):
        plt.plot(scores, marker='o', label=labels[i])
    plt.xlabel('Resume Number')
    plt.ylabel('Score')
    plt.title('Career Tracking: Skill Match & Semantic Scores')
    plt.legend()
    plt.grid(True)
    plt.savefig(output_file)
    plt.close()

if __name__ == "__main__":
    # Example usage for testing (update paths and data as needed)
    missing_skills = {"TensorFlow", "AWS", "Docker", "Kubernetes"}
    matched_skills = {"Python": 10, "SQL": 7, "Machine Learning": 5}
    plot_wordcloud(missing_skills, 'wordcloud_test.png')
    plot_skill_gap_bar_chart({"TensorFlow": 3, "AWS": 4}, {"Python": 10, "SQL": 7}, 'bar_chart_test.png')
    plot_radar_chart(['Python', 'SQL', 'AWS'], [70, 80, 50], [90, 80, 70], 'radar_chart_test.png')
    plot_progress_bar(85, 'Skill Match %', 'progress_bar_test.png')
    plot_trend_graph([[75, 80, 85], [65, 70, 75]], ['Skill Match %', 'Semantic Score'], 'trend_graph_test.png')
