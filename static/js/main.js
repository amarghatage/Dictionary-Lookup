// This file contains custom JavaScript for the Flask Dictionary App.

document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('word-form');
    const input = document.getElementById('word-input');
    const meaningLabel = document.getElementById('meaning-label');

    form.addEventListener('submit', async function(event) {
        event.preventDefault();
        const word = input.value.trim();

        if (word) {
            meaningLabel.textContent = 'Loading...';
            try {
                const response = await fetch(`/get-meaning?word=${encodeURIComponent(word)}`);
                const data = await response.json();

                if (data.meaning) {
                    meaningLabel.textContent = data.meaning;
                } else {
                    meaningLabel.textContent = 'Meaning not found.';
                }
            } catch (error) {
                meaningLabel.textContent = 'Error fetching meaning.';
            }
        } else {
            meaningLabel.textContent = 'Please enter a word.';
        }
    });
});