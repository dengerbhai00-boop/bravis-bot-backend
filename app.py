import os
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
# Sirf ye ek line kafi hai sabhi domains ko allow karne ke liye
CORS(app)

UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route('/', methods=['GET'])
def home():
    return jsonify({"status": "live", "message": "Bravis Digital Automation Server is running!"}), 200

@app.route('/apply-pan', methods=['POST'])
def apply_pan():
    try:
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        dob = request.form.get('dob')
        
        print(f"--- NEW APPLICATION RECEIVED ---", flush=True)
        print(f"Name: {name} | Phone: {phone} | Email: {email} | DOB: {dob}", flush=True)
        
        files = request.files
        saved_files = []
        for file_key in files:
            file = files[file_key]
            if file and file.filename != '':
                filename = f"{phone}_{file_key}_{file.filename}"
                file.save(os.path.join(UPLOAD_FOLDER, filename))
                saved_files.append(filename)
                
        print(f"Files Saved: {saved_files}", flush=True)
        
        return jsonify({
            "status": "success",
            "message": f"Data received safely for {name}."
        }), 200

    except Exception as e:
        print(f"ERROR: {str(e)}", flush=True)
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))

