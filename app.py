from flask import Flask, render_template, request, jsonify, session
import engine
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/start', methods=['POST'])
def start_diagnosis():
    # Inisialisasi data di session
    session['disease_cf'] = {p: 0.0 for p in engine.PENYAKIT.keys()}
    session['asked_symptoms'] = []
    session['question_count'] = 1
    
    # Cari pertanyaan pertama
    next_symptom = engine.penentuan_pertanyaan_selanjutnya(session['disease_cf'], set(session['asked_symptoms']))
    
    if next_symptom:
        return jsonify({
            'status': 'question',
            'symptom_id': next_symptom,
            'description': engine.GEJALAS[next_symptom],
            'question_number': session['question_count']
        })
    else:
        return jsonify({'status': 'error', 'message': 'Tidak ada gejala yang tersedia.'})

@app.route('/api/answer', methods=['POST'])
def submit_answer():
    data = request.json
    symptom_id = data.get('symptom_id')
    answer_index = int(data.get('answer_index')) # 1-6
    
    if not symptom_id or not (1 <= answer_index <= 6):
        return jsonify({'status': 'error', 'message': 'Input tidak valid.'})

    # Ambil state dari session
    disease_cf = session['disease_cf']
    asked_symptoms = session['asked_symptoms']
    
    # Update CF jika user tidak menjawab "Tidak Mengalami" (6)
    user_cf_value = engine.BOBOT_USER[answer_index]
    if user_cf_value > 0:
        disease_cf = engine.update_certainty_factor(disease_cf, symptom_id, user_cf_value)
    
    # Catat gejala yang sudah ditanyakan
    asked_symptoms.append(symptom_id)
    session['disease_cf'] = disease_cf
    session['asked_symptoms'] = asked_symptoms
    session['question_count'] += 1
    
    # Cari pertanyaan selanjutnya
    next_symptom = engine.penentuan_pertanyaan_selanjutnya(disease_cf, set(asked_symptoms))
    
    if next_symptom:
        return jsonify({
            'status': 'question',
            'symptom_id': next_symptom,
            'description': engine.GEJALAS[next_symptom],
            'question_number': session['question_count']
        })
    else:
        # Selesai, berikan hasil
        hasil_akhir = {p: cf for p, cf in disease_cf.items() if cf > 0}
        hasil_terurut = sorted(hasil_akhir.items(), key=lambda item: item[1], reverse=True)
        
        if hasil_terurut:
            top_p_id = hasil_terurut[0][0]
            top_cf = hasil_terurut[0][1]
            
            # Format kemungkinan lainnya
            other_possibilities = []
            if len(hasil_terurut) > 1:
                for p_id, cf in hasil_terurut[1:]:
                    other_possibilities.append({
                        'name': engine.PENYAKIT[p_id],
                        'cf': round(cf * 100, 2)
                    })

            return jsonify({
                'status': 'result',
                'diagnosis': engine.PENYAKIT[top_p_id],
                'confidence': round(top_cf * 100, 2),
                'solution': engine.SOLUSI[top_p_id],
                'others': other_possibilities
            })
        else:
            return jsonify({
                'status': 'result',
                'diagnosis': 'Sehat / Tidak Terdeteksi',
                'confidence': 0,
                'solution': 'Tidak ada gejala yang menunjukkan penyakit jerawat tertentu. Tetap jaga kebersihan wajah Anda.',
                'others': []
            })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
