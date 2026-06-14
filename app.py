from flask import Flask, render_template, request, jsonify
import statistics

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    data_str = request.json.get('data', '')
    values = []
    for num in data_str.replace('，', ',').replace(' ', ',').split(','):
        num = num.strip()
        if num:
            values.append(float(num))
    
    if len(values) < 3:
        return jsonify({'error': '请至少输入3个数据'})
    
    mean_val = statistics.mean(values)
    sd_val = statistics.stdev(values)
    cv_val = (sd_val / mean_val) * 100 if mean_val != 0 else 0
    
    return jsonify({
        'mean': round(mean_val, 1),
        'sd': round(sd_val, 1),
        'cv': round(cv_val, 1)
    })

if __name__ == '__main__':
    app.run(debug=True)