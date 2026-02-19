document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('microbiome-form');
    const resultsDiv = document.getElementById('results');

    form.addEventListener('submit', function(event) {
        event.preventDefault();

        // Collect user input from the form
        const formData = new FormData(form);
        const microbiomeData = Array.from(formData.entries()).reduce((acc, [key, value]) => {
            acc[key] = parseFloat(value);
            return acc;
        }, {});

        // Send data to Flask backend for processing
        fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(microbiomeData)
        })
        .then(response => response.json())
        .then(data => {
            resultsDiv.innerHTML = `<p><strong>Diet Recommendations:</strong> ${data.recommendations}</p>`;
        })
        .catch(error => {
            console.error('Error:', error);
            resultsDiv.innerHTML = '<p>Error processing your request. Please try again later.</p>';
        });
    });
});