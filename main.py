from flask import Flask, request, jsonify, render_template
import ml_logic
import database
import requests
import os

app = Flask(__name__, template_folder='templates')


# Home route
@app.route('/')
def home():
    return render_template('index.html')


# Recommendation route
@app.route('/recommend', methods=['POST'])
def recommend():
    try:
        # Get data from frontend
        data = request.get_json()

        # 🔑 Get API key from environment (SAFE)
        API_KEY = os.getenv("API_KEY")

        if not API_KEY:
            return jsonify({"error": "API key not configured"}), 500

        # 🔗 API URL
        url = "https://api.groq.com/openai/v1/chat/completions"

        # Prompt
        prompt = f"""
        Skills: {data.get('skills')}
        Interests: {data.get('interests')}
        Academic Performance: {data.get('academicPerformance')}

        Suggest best career and learning roadmap.
        """

        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": "llama3-8b-8192",
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }

        # Call API
        response = requests.post(url, json=payload, headers=headers)
        api_result = response.json()

        # Safe extraction
        ai_output = ""
        if "choices" in api_result:
            ai_output = api_result["choices"][0]["message"]["content"]

        # ML logic
        result = ml_logic.recommend_career(
            data.get('skills'),
            data.get('interests'),
            data.get('academicPerformance')
        )

        recommended_career = result[0]
        learning_roadmap = result[1]

        # Skill gaps
        skill_gaps = ml_logic.identify_skill_gaps(
            data.get('skills'),
            recommended_career
        )

        # Store data
        database.store_user(data)

        for skill in data.get('skills', []):
            database.store_skill(skill)

        for career in ml_logic.career_dataset:
            database.store_career(
                career,
                ml_logic.career_dataset[career]
            )

        # Final response
        return jsonify({
            "recommendedCareer": recommended_career,
            "skillGaps": skill_gaps,
            "learningRoadmap": learning_roadmap,
            "aiResponse": ai_output
        })

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"error": str(e)}), 500


# Run app (production compatible)
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)