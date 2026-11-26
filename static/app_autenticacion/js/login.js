document.addEventListener('DOMContentLoaded', () => {
    console.log('Archivo login.js cargado correctamente.');

    const loginForm = document.getElementById('loginForm');

    if (loginForm) {
        loginForm.addEventListener('submit', function () {
            const submitBtn = this.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.textContent = 'Ingresando...';
            }
        });
    }
});
