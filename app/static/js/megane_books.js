document.addEventListener("DOMContentLoaded", () => {
    // === Confirmação de exclusão ===
    document.querySelectorAll("form .btn-danger").forEach(button => {
        button.addEventListener("click", e => {
            if (!confirm("Tem certeza que deseja excluir este livro?")) {
                e.preventDefault();
            }
        });
    });

    // === Fallback para imagens quebradas ===
    document.querySelectorAll("img").forEach(img => {
        img.addEventListener("error", () => {
            img.src = "/static/images/default_cover.jpg";
        });
    });

    // === Destaque em linhas da tabela ===
    document.querySelectorAll("table tbody tr").forEach(row => {
        row.addEventListener("mouseenter", () => row.style.backgroundColor = "#f0f8ff");
        row.addEventListener("mouseleave", () => row.style.backgroundColor = "");
    });

    // === Feedback visual nos botões ===
    document.querySelectorAll("a.btn, button.btn").forEach(btn => {
        btn.addEventListener("mousedown", () => btn.style.transform = "scale(0.97)");
        btn.addEventListener("mouseup", () => btn.style.transform = "scale(1)");
    });
});
