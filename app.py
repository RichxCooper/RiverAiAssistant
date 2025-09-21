from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "River AI Assistant is running!"

@app.route('/weather')
def weather():
    city = request.args.get('city', 'Houston')
    # Dummy response for demonstration
    return jsonify({"city": city, "weather": "Sunny"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
