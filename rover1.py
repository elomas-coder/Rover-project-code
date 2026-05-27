from flask import Flask
import RPi.GPIO as GPIO

app = Flask(__name__)

# GPIO SETUP
GPIO.setmode(GPIO.BCM)

IN1 = 17
IN2 = 27
IN3 = 22
IN4 = 23

GPIO.setup(IN1, GPIO.OUT)
GPIO.setup(IN2, GPIO.OUT)
GPIO.setup(IN3, GPIO.OUT)
GPIO.setup(IN4, GPIO.OUT)

html = """
<!DOCTYPE html>
<html>
<head>
    <title>Rover Control</title>

    <style>
        body {
            background: #111;
            color: white;
            font-family: Arial;
            text-align: center;
            margin-top: 50px;
        }

        h1 {
            font-size: 40px;
        }

        .controls {
            display: grid;
            grid-template-columns: 120px 120px 120px;
            gap: 20px;
            justify-content: center;
            margin-top: 40px;
        }

        button {
            height: 80px;
            font-size: 22px;
            border: none;
            border-radius: 15px;
            cursor: pointer;
            background: #00bfff;
            color: white;
        }

        .stop {
            background: red;
        }
    </style>
</head>

<body>

<h1>Rover Controller</h1>

<div class="controls">

    <div></div>
    <button onclick="send('forward')">↑</button>
    <div></div>

    <button onclick="send('left')">←</button>
    <button class="stop" onclick="send('stop')">■</button>
    <button onclick="send('right')">→</button>

    <div></div>
    <button onclick="send('backward')">↓</button>
    <div></div>

</div>

<script>
function send(command) {
    fetch('/' + command);
}
</script>

</body>
</html>
"""

@app.route('/')
def home():
    return html

@app.route('/forward')
def forward():

    GPIO.output(IN1, True)
    GPIO.output(IN2, False)

    GPIO.output(IN3, True)
    GPIO.output(IN4, False)

    return "ok"

@app.route('/backward')
def backward():

    GPIO.output(IN1, False)
    GPIO.output(IN2, True)

    GPIO.output(IN3, False)
    GPIO.output(IN4, True)

    return "ok"

@app.route('/left')
def left():

    GPIO.output(IN1, False)
    GPIO.output(IN2, True)

    GPIO.output(IN3, True)
    GPIO.output(IN4, False)

    return "ok"

@app.route('/right')
def right():

    GPIO.output(IN1, True)
    GPIO.output(IN2, False)

    GPIO.output(IN3, False)
    GPIO.output(IN4, True)

    return "ok"

@app.route('/stop')
def stop():

    GPIO.output(IN1, False)
    GPIO.output(IN2, False)

    GPIO.output(IN3, False)
    GPIO.output(IN4, False)

    return "ok"

app.run(host='0.0.0.0', port=5000)