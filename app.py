from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello_world():
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>DevOps App</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                text-align: center;
                margin-top: 100px;
                background-color: #f0f0f0;
            }}
            h1 {{
                color: #333;
            }}
            .container {{
                background-color: white;
                padding: 40px;
                border-radius: 10px;
                box-shadow: 0 0 10px rgba(0,0,0,0.1);
                display: inline-block;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>¡Hola Mundo DevOps!</h1>
            <p>Esta es una aplicación Python Flask en un contenedor Docker</p>
            <p>Hostname: {os.uname().nodename}</p>
        </div>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)