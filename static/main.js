document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('prediction-form');
    const submitBtn = form.querySelector('.primary-btn');
    const btnText = submitBtn.querySelector('.btn-text');
    const spinner = submitBtn.querySelector('.spinner');
    
    const assessmentView = document.getElementById('assessment-view');
    const resultsView = document.getElementById('results-view');
    
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        // UI Loading State
        submitBtn.disabled = true;
        btnText.style.display = 'none';
        spinner.classList.remove('disable');
        
        // Gather data
        const formData = new FormData(form);
        const data = Object.fromEntries(formData.entries());
        
        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });
            
            const result = await response.json();
            
            if (response.ok) {
                renderResults(result);
            } else {
                alert('Error: ' + result.message);
            }
        } catch (error) {
            console.error('Error fetching prediction:', error);
            alert('Failed to connect to the prediction server.');
        } finally {
            // Restore UI
            submitBtn.disabled = false;
            btnText.style.display = 'block';
            spinner.classList.add('disable');
        }
    });
    
    function renderResults(res) {
        assessmentView.style.display = 'none';
        resultsView.style.display = 'flex';
        
        const path = document.getElementById('risk-circle-path');
        const text = document.getElementById('risk-percentage');
        const label = document.getElementById('risk-label');
        const msg = document.getElementById('risk-msg');
        const sysMsg = document.getElementById('system-msg');
        
        // Probability comes back as 0.0 to 1.0 (or mock logic)
        const prob = Math.round(res.probability * 100);
        
        // Reset classes
        path.classList.remove('risk-color-low', 'risk-color-med', 'risk-color-high');
        label.classList.remove('risk-color-low', 'risk-color-med', 'risk-color-high');
        
        let colorClass = 'risk-color-low';
        let labelText = 'Low Risk';
        let msgText = 'The shipment is highly likely to arrive without disruptions.';
        
        if (prob >= 70) {
            colorClass = 'risk-color-high';
            labelText = 'High Risk';
            msgText = 'A disruption is highly likely to occur. Consider mitigating actions.';
        } else if (prob >= 40) {
            colorClass = 'risk-color-med';
            labelText = 'Moderate Risk';
            msgText = 'There is notable risk for this shipment route and conditions.';
        }
        
        if (res.prediction === 1) {
            msgText = 'Model flags an explicit disruption event for this shipment.';
            if (prob < 50) {
                // edge case adjustment for representation
                colorClass = 'risk-color-med';
            }
        }
        
        path.classList.add(colorClass);
        label.classList.add(colorClass);
        
        // Animate stroke and text
        setTimeout(() => {
            path.setAttribute('stroke-dasharray', `${prob}, 100`);
            animateCounter(text, prob);
        }, 100);
        
        label.textContent = labelText;
        msg.textContent = msgText;
        sysMsg.innerHTML = res.status === 'mock' 
            ? `<strong>Notice:</strong> ${res.message}` 
            : `<em>Model inference successful.</em>`;
    }
    
    function animateCounter(element, target) {
        let current = 0;
        const incr = target / 30; // 30 frames
        const interval = setInterval(() => {
            current += incr;
            if (current >= target) {
                current = target;
                clearInterval(interval);
            }
            element.textContent = Math.round(current) + '%';
        }, 30);
    }
});
