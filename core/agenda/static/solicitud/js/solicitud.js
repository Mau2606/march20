const $ritLetra = document.getElementById('id_rit_solicitud_0');
const $ritNumero = document.getElementById('id_rit_solicitud_1');
const $ritAnio = document.getElementById('id_rit_solicitud_2');

const $divTipoAud = document.getElementById('divTipoAud');
const $divBtnTipoAud = document.querySelector('#divbuttonsTipoAud');

const $notDdo = document.getElementsByName('not_ddo');

let selTipoAud = ''


const formSolicitud = {
    initialize: () => {

        formSolicitud.letraTiposAudiencias();
        /* Carga los tipos de audiencia, según la letra seleccionada*/
        $ritLetra.addEventListener('change', (e) => {
            formSolicitud.letraTiposAudiencias(e.target.value)
        });


        $divBtnTipoAud.addEventListener('change', (e) => {
            let radios = document.getElementsByName('tipo_audiencia');

            for (let radio of radios) {
                if (radio.checked) {
                    selTipoAud = radio.value
                    console.log(radio)

                    break
                }
            }
        })

        //btn reiniciar
        document.getElementById('btn-restart').addEventListener('click', () => {
            formSolicitud.reiniciarform()
        })

    },
    letraTiposAudiencias: (letra = 'A') => {
        let opc = 0
        switch (letra) {
            case 'A':
            case 'F':
            case 'I':
            case 'P':
            case 'R':
            case 'S':
                $divBtnTipoAud.querySelectorAll('label')[3].setAttribute('style', 'display:none');
                break;
            case 'X':
                $divBtnTipoAud.querySelectorAll('label')[3].setAttribute('style', 'display:block');
                break
            default:
                $divBtnTipoAud.querySelectorAll('label')[2].setAttribute('style', 'display:block');
                $divBtnTipoAud.querySelectorAll('label')[3].setAttribute('style', 'display:none');
        }

    },


    reiniciarform: () => {
        Swal.fire({
            showClass: {
                popup: 'animate__animated animate__backInUp',

            },
            hideClass: {
                popup: 'animate__animated animate__backOutDown'
            },
            title: 'Eliminación',
            text: "¿Está seguro que desea reinciar el formulario?",
            icon: 'question',
            showCancelButton: true,
            confirmButtonColor: '#3085d6',
            cancelButtonColor: '#d33',
            cancelButtonText: 'No',
            confirmButtonText: 'Si',

        }).then((result) => {
            if (result.isConfirmed) {
                window.location.reload()
            }
        });
    }


}

if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            formSolicitud.initialize();
        }
    });
} else {
    formSolicitud.initialize();
}