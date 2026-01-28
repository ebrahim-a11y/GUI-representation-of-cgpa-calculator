from flask import Flask, render_template, send_from_directory

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

# If we wanted an API endpoint (optional, but good for demo)
# @app.route('/api/calculate', methods=['POST'])
# def calculate():
#     ...

if __name__ == '__main__':
    app.run(debug=True)
