from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return '''
    <h1>Flask App is Working!</h1>
    <p>This confirms the Flask app is running correctly.</p>
    <p>If you see this, we can proceed to fix the main blog app.</p>
    '''

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
