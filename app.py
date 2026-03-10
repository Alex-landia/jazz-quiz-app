from flask import Flask, request, jsonify
import random
import os

app = Flask(__name__)

# Jazz guitarist quiz questions and answers
GUITARISTS = {
    "Django Reinhardt": {
        "era": "1930s-1950s",
        "style": "Gypsy jazz",
        "nationality": "Belgian-born Roma"
    },
    "Wes Montgomery": {
        "era": "1950s-1960s",
        "style": "Hard bop",
        "nationality": "American"
    },
    "John Coltrane": {
        "era": "1950s-1960s",
        "style": "Free jazz",
        "nationality": "American"
    },
    "Bill Evans": {
        "era": "1950s-1980s",
        "style": "Modal jazz",
        "nationality": "American"
    },
    "Pat Metheny": {
        "era": "1970s-present",
        "style": "Fusion",
        "nationality": "American"
    },
    "Joe Satriani": {
        "era": "1980s-present",
        "style": "Rock fusion",
        "nationality": "American"
    },
    "John McLaughlin": {
        "era": "1960s-present",
        "style": "Jazz fusion",
        "nationality": "British"
    }
}

@app.route('/api/jazz-quiz', methods=['POST'])
def jazz_quiz():
    """
    Jazz guitarist quiz endpoint.
    Accepts: action (get_question, check_answer)
    Returns: question with multiple choice or answer feedback
    """
    try:
        data = request.get_json()
        action = data.get('action', 'get_question')
        
        if action == 'get_question':
            guitarist = random.choice(list(GUITARISTS.keys()))
            info = GUITARISTS[guitarist]
            
            # Create multiple choice options
            wrong_answers = random.sample(
                [g for g in GUITARISTS.keys() if g != guitarist], 
                3
            )
            options = [guitarist] + wrong_answers
            random.shuffle(options)
            
            return jsonify({
                "question": f"Which jazz guitarist is known for {info['style']} and played from {info['era']}?",
                "options": options,
                "correct_answer": guitarist,
                "hint": f"Nationality: {info['nationality']}"
            })
        
        elif action == 'check_answer':
            user_answer = data.get('answer')
            correct_answer = data.get('correct_answer')
            
            if user_answer == correct_answer:
                info = GUITARISTS[correct_answer]
                return jsonify({
                    "result": "correct",
                    "feedback": f"🎸 Correct! {correct_answer} is a legend in {info['style']}.",
                    "points": 10
                })
            else:
                correct_info = GUITARISTS[correct_answer]
                return jsonify({
                    "result": "incorrect",
                    "feedback": f"Not quite. The answer is {correct_answer}, known for {correct_info['style']}.",
                    "correct_answer": correct_answer,
                    "points": 0
                })
        
        else:
            return jsonify({"error": "Unknown action"}), 400
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
