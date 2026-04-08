document.addEventListener('DOMContentLoaded', () => {
    const landingView = document.getElementById('landing-view');
    const questionView = document.getElementById('question-view');
    const resultView = document.getElementById('result-view');
    const loading = document.getElementById('loading');
    
    const btnStart = document.getElementById('btn-start');
    const btnRestart = document.getElementById('btn-restart');
    const optionBtns = document.querySelectorAll('.option-btn');
    
    const questionText = document.getElementById('question-text');
    const progressBar = document.getElementById('progress-bar');
    const questionNumber = document.getElementById('question-number');
    
    const diagnosisName = document.getElementById('diagnosis-name');
    const confidenceCircle = document.getElementById('confidence-circle');
    const confidenceText = document.getElementById('confidence-text');
    const solutionText = document.getElementById('solution-text');
    const othersContainer = document.getElementById('others-container');
    const othersList = document.getElementById('others-list');

    let currentSymptomId = null;

    // Start Diagnosis
    btnStart.addEventListener('click', async () => {
        showLoading(true);
        try {
            const response = await fetch('/api/start', { method: 'POST' });
            const data = await response.json();
            
            if (data.status === 'question') {
                displayQuestion(data);
                switchView(landingView, questionView);
                document.body.classList.add('diagnosis-active');
            }
        } catch (error) {
            console.error('Error starting diagnosis:', error);
            alert('Gagal memulai diagnosa. Silakan coba lagi.');
        } finally {
            showLoading(false);
        }
    });

    // Handle Option Click
    optionBtns.forEach(btn => {
        btn.addEventListener('click', async () => {
            const answerIndex = btn.getAttribute('data-index');
            await submitAnswer(answerIndex);
        });
    });

    // Submit Answer
    async function submitAnswer(answerIndex) {
        showLoading(true);
        try {
            const response = await fetch('/api/answer', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    symptom_id: currentSymptomId,
                    answer_index: answerIndex
                })
            });
            const data = await response.json();

            if (data.status === 'question') {
                displayQuestion(data);
            } else if (data.status === 'result') {
                displayResult(data);
                switchView(questionView, resultView);
            }
        } catch (error) {
            console.error('Error submitting answer:', error);
            alert('Terjadi kesalahan saat mengirim jawaban.');
        } finally {
            showLoading(false);
        }
    }

    // Restart Diagnosis
    btnRestart.addEventListener('click', () => {
        switchView(resultView, landingView);
        document.body.classList.remove('diagnosis-active');
    });

    // Helper: Display Question
    function displayQuestion(data) {
        currentSymptomId = data.symptom_id;
        questionText.classList.remove('fade-in');
        void questionText.offsetWidth; // Trigger reflow
        questionText.textContent = `Apakah ${data.description}?`;
        questionText.classList.add('fade-in');
        
        questionNumber.textContent = `Pertanyaan ${data.question_number}`;
        
        // Progress bar (Estimated, assuming around 15-20 questions max for smooth UX)
        const progress = Math.min((data.question_number / 20) * 100, 95);
        progressBar.style.width = `${progress}%`;
    }

    // Helper: Display Result
    function displayResult(data) {
        diagnosisName.textContent = data.diagnosis;
        solutionText.textContent = data.solution;
        
        // Circular Progress
        const cf = parseFloat(data.confidence).toFixed(2);
        confidenceText.textContent = `${cf}%`;
        confidenceCircle.setAttribute('stroke-dasharray', `${cf}, 100`);
        
        // Change color based on confidence
        if (cf > 80) confidenceCircle.style.stroke = '#10b981'; // Green
        else if (cf > 50) confidenceCircle.style.stroke = '#2563eb'; // Blue
        else confidenceCircle.style.stroke = '#f59e0b'; // Amber

        // Others
        if (data.others && data.others.length > 0) {
            othersContainer.classList.remove('hidden');
            othersList.innerHTML = '';
            data.others.forEach(item => {
                const li = document.createElement('li');
                const itemCf = parseFloat(item.cf).toFixed(2);
                li.innerHTML = `<span>${item.name}</span><strong>${itemCf}%</strong>`;
                othersList.appendChild(li);
            });
        } else {
            othersContainer.classList.add('hidden');
        }
    }

    // UI Helpers
    function switchView(from, to) {
        from.classList.add('hidden');
        to.classList.remove('hidden');
        to.classList.add('fade-in');
    }

    function showLoading(isLoading) {
        if (isLoading) {
            loading.classList.remove('hidden');
            appContainer.style.opacity = '0.3';
            appContainer.style.pointerEvents = 'none';
        } else {
            loading.classList.add('hidden');
            appContainer.style.opacity = '1';
            appContainer.style.pointerEvents = 'auto';
        }
    }

    const appContainer = document.getElementById('app-container');
});
