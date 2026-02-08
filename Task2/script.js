document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('greeting-form');
    const greetingMessage = document.getElementById('greeting-message');

    form.addEventListener('submit', (e) => {
        e.preventDefault();
        const usernameInput = document.getElementById('username');
        const name = usernameInput.value.trim();

        if (name) {
            greetingMessage.textContent = `Hello ${name}`;
            // Optional: clear input or keep it? Instructions say "without reloading page". Keeping input is fine unless requested to clear.
            // Task 4 adds a reset button to clear, so here maybe we don't clear automatically or we do? Usually submit doesn't clear unless requested.
        } else {
            greetingMessage.textContent = '';
        }
    });
});
