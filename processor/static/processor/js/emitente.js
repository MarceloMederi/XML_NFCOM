document.addEventListener("DOMContentLoaded", () => {

    const preset = document.getElementById("id_preset");

    if (!preset) return;

    preset.addEventListener("change", carregarPreset);

});

async function carregarPreset() {

    const nomePreset = document.getElementById("id_preset").value;

    try {

        const response = await fetch(`/api/preset/${encodeURIComponent(nomePreset)}/`);

        if (!response.ok) {
            throw new Error("Erro ao carregar preset.");
        }

        const dados = await response.json();

        preencherCampos(dados);

    } catch (erro) {

        console.error(erro);

    }

}

function preencherCampos(dados) {

    Object.entries(dados).forEach(([campo, valor]) => {

        const input = document.getElementById(`id_${campo}`);

        if (input) {
            input.value = valor ?? "";
        }

    });

}