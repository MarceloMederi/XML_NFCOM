document.addEventListener("DOMContentLoaded", () => {

    const dropArea = document.getElementById("drop-area");
    const input = document.getElementById("id_arquivo");
    const fileName = document.getElementById("file-name");

    if (!dropArea || !input) return;

    dropArea.addEventListener("click", () => {
        input.click();
    });

    input.addEventListener("change", () => {
        atualizarArquivo(input.files);
    });

    dropArea.addEventListener("dragover", (e) => {
        e.preventDefault();
        dropArea.classList.add("dragover");
    });

    dropArea.addEventListener("dragleave", () => {
        dropArea.classList.remove("dragover");
    });

    dropArea.addEventListener("drop", (e) => {
        e.preventDefault();

        dropArea.classList.remove("dragover");

        input.files = e.dataTransfer.files;

        atualizarArquivo(input.files);
    });

    function atualizarArquivo(files){

        if(files.length === 0)
            return;

        const arquivo = files[0];

        fileName.textContent = "✔ " + arquivo.name;

        fileName.classList.remove("d-none");
        
        const botao = document.getElementById("btn-processar");

        if (botao) {
            botao.disabled = false;
            botao.textContent = "PROCESSAR XML";
        }

    }

});