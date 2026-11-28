// JavaScript vanilla: vista previa de la foto y confirmación antes de borrar
document.addEventListener("DOMContentLoaded", () => {
    const entradaFoto = document.getElementById("foto");
    const vistaPrevia = document.getElementById("vista-previa");

    if (entradaFoto && vistaPrevia) {
        entradaFoto.addEventListener("change", () => {
            const archivo = entradaFoto.files[0];
            if (archivo) {
                vistaPrevia.src = URL.createObjectURL(archivo);
                vistaPrevia.hidden = false;
            }
        });
    }

    const formularioBorrar = document.getElementById("form-borrar");
    if (formularioBorrar) {
        formularioBorrar.addEventListener("submit", (evento) => {
            if (!confirm("¿Seguro que deseas borrar este contacto?")) {
                evento.preventDefault();
            }
        });
    }
});
