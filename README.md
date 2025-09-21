# River AI Assistant

A simple AI assistant project with a Flask web server.

## Features
- Flask web server with a home route and a weather endpoint
- Easily extensible for more AI or API features

## Getting Started

### Prerequisites
- Python 3.8+
- pip

### Installation
1. Clone the repository:
   ```
   git clone https://github.com/RichxCooper/RiverAiAssistant.git
   cd RiverAiAssistant
   ```
2. Install dependencies:
   ```
   pip install flask
   ```

### Running the App
```
python app.py
```
Visit [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

#### Weather Endpoint Example
```
http://127.0.0.1:5000/weather?city=Houston
```

## Deployment
You can deploy this app to any platform that supports Python and Flask (Heroku, Render, etc).

## License
MIT
