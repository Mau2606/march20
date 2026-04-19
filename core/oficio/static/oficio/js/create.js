const formatRit = /^[ACEFIMPRSTVWXZ]-([1-9]{1})([0-9]{0,4})-(20[0-2][0-9])$/i;
let tabla
const $tribunal = document.getElementById('id_tribunal');
const $juez = document.getElementById('id_juez');
const $formaEnvio = document.getElementById('id_forma_envio');
const divJuez = document.getElementById('divJuez');
const divFormaEnvio = document.getElementById('divFormaEnvio');

function instituciónTexto(datos) {
    let institucion = '';
    if (datos !== '') {
        let fono = '';
        if (typeof (datos.fono) !== 'object')
            fono = "fono: " + datos.fono.split(',')[0] + ", "

        institucion = datos.nombre.toUpperCase();
        institucion += " ubicado en " + datos.direccion + ", " + datos.comuna.nombre + ", ";
        institucion += fono;
        institucion += "email: " + datos.emails.split(',')[0];
    }
    return institucion;
}

function agregar_row_oficios(data) {
    let row = data.ok

    let inst = data.institucion !==''?instituciónTexto(data.institucion):row.institucion;

    let btn_copiar = `<button type="button" class="btn btn-outline-dark btn-xs copiar rounded"
          data-clipboard-text="${inst}"
          title="Copiar a portapapeles datos para oficio"><i class="far fa-clipboard"></i></button>`

    let juez = row.juez !== '' ? `<div class="d-flex justify-content-center" title="${row.juez.nombre_completo}">${row.juez.siglas}</div>` : 'N/A'

    tabla.row.add([
        row.id,
        row.tribunal.substring(0, 5),
        `<div class="d-flex justify-content-between W-100">
            <div><span class="text-bold">${row.numero}</span></div>
            <div>
                <button type="button" class="btn btn-link btn-xs copiar far fa-copy" data-clipboard-text="${row.numero}"></button>
            </div>
        </div>`
        ,
        row.rit,
        `<div class="d-flex justify-content-between">
            <div><span style="font-size: 12px;">${row.institucion}</span> </div> 
            <div>${btn_copiar} </div>
         </div> 
         <div class="d-flex justify-content-between">
            <span style="font-size: 12px;">RUT SITFA: ${row.rut_sitfa !== undefined ? row.rut_sitfa : 'S/I'}</span>
         </div>
        `
        ,
        row.motivo,
        juez,
        row.forma_envio !== '' ? row.forma_envio : 'N/A',
        row.estado]).draw(false);
}

const form = {
    initialize: () => {
        tabla = $('#data').DataTable({
            paging: true,
            //ordering: false,
            info: true,
            searching: false,
            order: [[0, 'desc']],
            columnDefs: [
                {
                    targets: [-1, -2, -3, -4, -5, -6, -7, -8],
                    "orderable": false
                },
                {
                    targets: -9,
                    "visible": false,
                }
            ]
        });

        document.getElementById('id_rit').addEventListener('blur', (e) => {
            //let valor = e.target.value;
            e.target.value = e.target.value.trim();
            form.validarRIT(e.target);
        });

        document.getElementById('id_rit').addEventListener('keyup', (e) => {
            e.target.value = e.target.value.toUpperCase()
        });

        document.getElementById('id_institucion').addEventListener('keyup', (e) => {
            e.target.value = e.target.value.toUpperCase()
        });

        document.getElementById('id_motivo').addEventListener('keyup', (e) => {
            e.target.value = e.target.value.toLowerCase()
        });

        //form.buscarInstitucion();
        document.querySelector('#enviarOficio').addEventListener('click', (e) => {
            e.preventDefault();

            if ($tribunal.value === 2) {
                if ($juez.value === '' || $formaEnvio.value === '') {
                    alert("error, complente formulario");
                    return false
                }
            }

            form.obtener_numero(document.forms[0]);
        })

        document.getElementById('copyRit').addEventListener('click', () => {
            form.pegarRit();
        });

        document.querySelector("#id_tribunal").addEventListener('change', (e) => {
            if (e.target.value == 2) {
                divJuez.style.display = 'block';
                divFormaEnvio.style.display = 'block';
                $juez.setAttribute("required", "")
                $formaEnvio.setAttribute("required", "")
            } else {
                divJuez.style.display = 'none';
                $juez.value = '';
                $formaEnvio.value = '';
                divFormaEnvio.style.display = 'none';
                $juez.removeAttribute("required")
                $formaEnvio.removeAttribute("required")
            }

        })


    },

    validarRIT: (valor) => {
        if (!formatRit.test(valor.value)) {
            valor.setCustomValidity('RIT no válido');
            valor.value = "";
            valor.focus();

            return false
        }
    },

    buscarInstitucion: () => {
        // const $institucion = document.getElementById('id_institucion')
        // $institucion.addEventListener('keydown', () => {
        //     console.log($institucion.value)
        // })


    },

    obtener_numero: (form) => {
        let parameters = new FormData(form);
        $.ajax({
            url: '/oficio/add/',
            type: 'POST',
            data: parameters,
            dataType: 'json',
            processData: false,
            contentType: false,
            headers: {
                'X-CSRFToken': csrftoken
            }
        }).done(function (data) {
            if (!data.hasOwnProperty('error')) {
                console.log('insertado');
                agregar_row_oficios(data);
                document.forms[0].reset();
                divFormaEnvio.style.display = 'none';
                divJuez.style.display = 'none';
                return false;
            }
            message_error(data.error);
        }).fail(function (jqXHR, textStatus, errorThrown) {
            alert(textStatus + ': ' + errorThrown);
        }).always(function (data) {

        });
    },
    pegarRit: () => {
        navigator.clipboard.readText()
            .then(texto => {
                let $rit = document.getElementById('id_rit')
                if (formatRit.test(texto.trim())) {
                    $rit.value = texto.trim();
                } else {

                    Swal.fire({
                        title: 'Error!',
                        html: 'Formato de RIT no válido',
                        icon: 'error',
                    }).then((result) => {
                        if (result.isConfirmed) {
                            $rit.value = '';
                            $rit.focus();
                        }
                    });
                }


            })
            .catch(error => {
                // Por si el usuario no da permiso u ocurre un error
                console.log("Hubo un error: ", error);
            });
    },


}


if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            form.initialize();
        }
    });
} else {
    form.initialize();
}