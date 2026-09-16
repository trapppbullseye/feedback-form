from flask import Flask, jsonify, render_template
app = Flask(__name__)
@app.route('/') def index(): return render_template('index.html', name="feedback-form", desc="Collect feedback with anonymous submissions")
@app.route('/api/health') def health(): return jsonify({"app":"feedback-form","status":"ok"})
if __name__ == '__main__': app.run(port=5000)
