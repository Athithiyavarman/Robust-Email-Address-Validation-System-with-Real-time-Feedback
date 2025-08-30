from flask import Flask, request, jsonify
import re

app = Flask(__name__)

email_regex = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

@app.route('/validate-email', methods=['POST'])
def validate_email():
    """
    API endpoint to validate an email address sent from the frontend.
    """
    # 1. Get the data from the request
    data = request.get_json()
    if not data or 'email' not in data:
        return jsonify({'error': 'Email not provided'}), 400
    
    email_address = data['email']

    
    if re.fullmatch(email_regex, email_address):
        # 3. If valid, return a success message
        return jsonify({
            'message': 'Success! Email address format is valid.'
        }), 200
    else:
        
        return jsonify({
            'error': 'Error: Invalid email address format. Please check your entry.'
        }), 400

if __name__ == '__main__':
    # To run, open your terminal in the backend directory and type:
    # python app.py
    # This will run the Flask development server
    app.run(host='0.0.0.0', port=5000, debug=True)
