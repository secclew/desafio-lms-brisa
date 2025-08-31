// Foco automático no primeiro campo do formulário de registro
document.addEventListener("DOMContentLoaded", function() {
    const usernameInput = document.querySelector("input[name='username']");
    if(usernameInput) usernameInput.focus();
});
