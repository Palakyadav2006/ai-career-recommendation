from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/recommend', methods=['POST'])
def recommend():
    data = request.get_json()
    # Process data and connect with ML model here
    recommended_career = "Software Engineer"
    skill_gaps = ["Python", "Machine Learning"]
    learning_roadmap = ["Python course", "Machine Learning tutorial"]

    return jsonify({
        "recommendedCareer": recommended_career,
        "skillGaps": skill_gaps,
        "learningRoadmap": learning_roadmap
    })

if __name__ == '__main__':
    app.run(debug=True)
