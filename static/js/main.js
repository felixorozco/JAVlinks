$(document).ready(function() {

    $("#miForm").on("submit", function(e) {
        e.preventDefault(); // Evita recargar la página

        $.ajax({
            url: "/procesar",
            type: "POST",
            data: $(this).serialize(), // Envía los datos del formulario
            success: function(res) {
                $("#respuesta").html(`
                    <h2 id="respuestaTexto" class="p-3 mb-2 text-white text-center">
                        ${res.mensaje}
                    <button id="copiarBtn" class="btn-copiar">📋</button>
                    </h2>`).fadeIn(300);
            },
            error: function() {
                $("#respuesta").hide().html(
                    `<p style="color: red;">Ocurrió un error</p>`
                ).fadeIn(300);
            }
        });
    });
    $(document).on("click", "#copiarBtn", function() {
        const texto = $("#respuestaTexto")
            .clone()
            .children()
            .remove()
            .end()
            .text()
            .trim();

        copiarUniversal(texto);
    });

    function copiarUniversal(texto) {
        const temp = document.createElement("textarea");
        temp.value = texto;

        // Necesario para iPhone
        temp.style.position = "fixed";
        temp.style.top = "-9999px";
        temp.style.left = "-9999px";
        temp.style.opacity = "0";

        document.body.appendChild(temp);

        temp.focus();
        temp.select();

        try {
            document.execCommand("copy");
        } catch (err) {
            console.error("No se pudo copiar", err);
        }

        document.body.removeChild(temp);

        // Animación del botón
        $("#copiarBtn").text("✔️");
        setTimeout(() => $("#copiarBtn").text("📋"), 1500);
    }
});
