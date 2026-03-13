$(document).ready(function() {

    $("#miForm").on("submit", function(e) {
        e.preventDefault(); // Evita recargar la página

        $.ajax({
            url: "/procesar",
            type: "POST",
            data: $(this).serialize(), // Envía los datos del formulario
            success: function(res) {
                $("#respuesta").hide().html(
                    `<h2 class="p-3 mb-2 bg-dark text-white text-center">${res.mensaje}</h2>`
                ).fadeIn(300);
            },
            error: function() {
                $("#respuesta").hide().html(
                    `<p style="color: red;">Ocurrió un error</p>`
                ).fadeIn(300);
            }
        });
    });

});
