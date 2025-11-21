from flask import Flask, request, jsonify, render_template
import google.generativeai as genai

app = Flask(__name__)

# Set up Google Bard (Gemini) API
GOOGLE_API_KEY = "AIzaSyCp31Mto6qfhowrc1d7S4Dlstaw3ToBDd8"
genai.configure(api_key=GOOGLE_API_KEY)

def chat_with_bard(user_input):
    """ Sends the user input to Google Bard (Gemini AI) and gets the response """
    try:
        model = genai.GenerativeModel("gemini-2.0-flash")  # Using Google's "gemini-pro" model
        response = model.generate_content(user_input)
        return response.text if response else "I couldn't find an answer, please try again!"
    except Exception as e:
        return f"Error: {str(e)}"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_input = data.get("message", "")
    response = chat_with_bard(user_input)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)
