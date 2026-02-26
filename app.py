# from flask import Flask, request, render_template_string
# from model.recommender import recommend_jobs

# app = Flask(__name__)

# HTML = """
# <h2>AI Job Recommendation System</h2>
# <form method="post">
#   <input name="skills" placeholder="Enter your skills (python, sql)" size="50">
#   <button type="submit">Recommend Jobs</button>
# </form>

# {% if jobs %}
#   <h3>Recommended Jobs:</h3>
#   <ul>
#     {% for job in jobs %}
#       <li>{{job['title']}} - Score: {{job['score']}}</li>
#     {% endfor %}
#   </ul>
# {% endif %}
# """

# @app.route("/", methods=["GET", "POST"])
# def home():
#     jobs = None
#     if request.method == "POST":
#         skills = request.form["skills"]
#         result = recommend_jobs(skills)
#         jobs = result.to_dict(orient="records")
#     return render_template_string(HTML, jobs=jobs)

# if __name__ == "__main__":
#     app.run(debug=True)



from flask import Flask, request, render_template
from model.recommender import recommend_jobs

# app = Flask(__name__)
app = Flask(__name__, template_folder="templates", static_folder="static")

@app.route("/", methods=["GET", "POST"])
def home():
    jobs = None
    if request.method == "POST":
        skills = request.form["skills"]
        result = recommend_jobs(skills)
        jobs = result.to_dict(orient="records")
    return render_template("index.html", jobs=jobs)

if __name__ == "__main__":
    app.run(debug=True)