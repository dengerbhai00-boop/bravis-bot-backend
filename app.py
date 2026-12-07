import os
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
# Sabhi domains (InfinityFree) aur file uploads ko full permission dene ke liye
CORS(app, resources={r"/*": {"origins": "*"}}, supports_credentials=True)

UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route('/', methods=['GET'])
def home():
    return jsonify({"status": "live", "message": "Bravis Digital Automation Server is running!"}), 200

# YAHAN OPTIONS BHI ADD KIYA HAI TAKI BROWSER SECURITY BLOCK NA KARE
@app.route('/apply-pan', methods=['POST', 'OPTIONS'])
def apply_pan():
    if request.method == 'OPTIONS':
        response = jsonify({"status": "ok"})
        response.headers.add("Access-Control-Allow-Origin", "*")
        response.headers.add("Access-Control-Allow-Headers", "*")
        response.headers.add("Access-Control-Allow-Methods", "POST, OPTIONS")
        return response, 200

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
        
        res = jsonify({
            "status": "success",
            "message": f"Data received safely for {name}."
        })
        res.headers.add("Access-Control-Allow-Origin", "*")
        return res, 200

    except Exception as e:
        print(f"ERROR: {str(e)}", flush=True)
        err_res = jsonify({"status": "error", "message": str(e)})
        err_res.headers.add("Access-Control-Allow-Origin", "*")
        return err_res, 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
