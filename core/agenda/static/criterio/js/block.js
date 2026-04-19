const tipo_sala = document.getElementById('tipo_sala').innerText.toLowerCase();
const $divTiposAudiencias = document.getElementById('divTipoAud').querySelectorAll('label');
const $divTiposRit = document.getElementById('divLetras').querySelectorAll('label');
const $divComplejidad = document.getElementById('divComplejidad').querySelectorAll('label');
const $divClasificacion = document.getElementById('divClasificacion').querySelectorAll('label');
const complejidadForm = document.getElementById('complejidad');
const clasificacionForm = document.getElementById('clasificacion');
const $chkLetras = document.getElementById('selAllLetras');

const listBlock = {
    /* estable el atributo data-tipo a las letras */
    addAtributoData: (letras) => {
        letras.forEach((ele) => {
            switch (ele.children[0].value) {
                case 'A':
                case 'F':
                case 'I':
                case 'P':
                case 'R':
                case 'S':
                case 'X':
                    ele.setAttribute('data-tipo', 'pifax')
                    break
                default:
                    ele.setAttribute('data-tipo', 'contenciosa')
            }
        })
    },

    resetFormBlock: () => {
        $divTiposAudiencias.forEach((ele) => {
            ele.classList.remove('active');
        });
        $divTiposRit.forEach((ele) => {
            ele.classList.remove('active');
        });
        $divComplejidad.forEach((ele) => {
            ele.classList.remove('active');
        });
        $divClasificacion.forEach((ele) => {
            ele.classList.remove('active');
        });
        document.getElementById('complejidad').style.display = "block"
        document.getElementById('clasificacion').style.display = "block"

    },

    /*  funcion que prepara el estado inicial del formulario de cración de bloques */
    newblock: () => {
        // radicada
        $divTiposAudiencias[4].classList.remove('btn-outline-info');
        $divTiposAudiencias[4].classList.add('btn-outline-secondary')
        // no aplica - complejidad
        $divComplejidad[3].classList.remove('btn-outline-dark');
        $divComplejidad[3].classList.add('btn-outline-secondary')
        // no aplica - clasificacion
        $divClasificacion[2].classList.remove('btn-outline-primary');
        $divClasificacion[2].classList.add('btn-outline-secondary')
        // agrega atributo data a las letras
        listBlock.addAtributoData($divTiposRit)


        if (tipo_sala == 'contenciosa' || tipo_sala == 'pifax') {
            // filtración de rit
            $divTiposRit.forEach((ele) => {

                if (ele.dataset.tipo != tipo_sala) {
                    ele.children[0].checked = false;
                    ele.classList.remove('active');
                    ele.style.display = 'none';
                }
            })

            /* Recorre los tipos de audiencias, desactivando y
               ocultando según tipo de sala
            */
            $divTiposAudiencias.forEach((ele) => {

                if (ele.children[0].value == 'especial' && tipo_sala == 'pifax') {
                    ele.children[0].checked = false;
                    ele.classList.remove('active');
                    ele.style.display = 'none';
                }
                if (ele.children[0].value == 'revision' && tipo_sala == 'contenciosa') {
                    ele.children[0].checked = false;
                    ele.classList.remove('active');
                    ele.style.display = 'none';
                }
            });
        }
        /* Si tipo de sala es pifax, selecciona la opcion "no aplica" de complejidad y Clasificación
        *
        */
        if (tipo_sala == 'pifax') {

            $divComplejidad.forEach((ele) => {
                ele.children[0].checked = ele.children[0].value == 'no aplica' ? true : false;
                ele.classList.remove('active');
                ele.style.display = 'none';

            });

            $divClasificacion.forEach((ele) => {
                ele.children[0].checked = ele.children[0].value == 'no aplica' ? true : false;
                ele.classList.remove('active');
                ele.style.display = 'none';
            });

            complejidadForm.style.display = 'none';
            clasificacionForm.style.display = 'none';

        }
        // abre el modal con el formulario
        $('#myModalBlock').modal();
    },

    /* maneja el estado de la radicada */
    btnRadicada: () => {
        const estadoRadicada = $divTiposAudiencias[4].children[0].checked;
        const complejidadNoAplica = $divComplejidad[3];
        const clasificadaNoAplica = $divClasificacion[2];


        // desactivamos las opciones activas distintas a la opc radicada.
        $divTiposAudiencias.forEach((ele) => {

            if (ele.children[0].getAttribute('id') != 'id_tipos_audiencias_4' && estadoRadicada == true) {
                ele.children[0].checked = false;
                ele.children[0].disabled = true;
                ele.classList.remove('active');
                ele.classList.add('disabled');

            } else {
                ele.children[0].disabled = false;
                ele.classList.remove('disabled');
            }
        });

        // activa y desactiva el estado de las letras y muestra o oculta segun tipo de sala
        $divTiposRit.forEach((ele) => {
            if (estadoRadicada == true) {
                ele.classList.add('active');
                ele.children[0].checked = estadoRadicada;
                $chkLetras.checked = estadoRadicada
                ele.style.display = 'block';
            } else {
                ele.classList.remove('active');
                ele.children[0].checked = estadoRadicada;
                ele.style.display = tipo_sala != 'mixta' ? 'none' : 'block';
                $chkLetras.checked = estadoRadicada
                // mostrar segun tipo de sala
                if (tipo_sala != 'mixta' && tipo_sala == ele.dataset.tipo) {
                    ele.style.display = 'block';
                }
            }
        });


        if (tipo_sala != 'pifax') {

            $divComplejidad.forEach((ele) => {
                if (estadoRadicada && ele.children[0].getAttribute('id') != 'id_complejidad_juicio_3') {
                    ele.children[0].checked = false;
                    ele.children[0].disabled = true;
                    ele.classList.remove('active');
                    ele.classList.add('disabled');
                } else {
                    ele.children[0].disabled = false;
                    ele.classList.remove('disabled');
                }
            });

            $divClasificacion.forEach((ele) => {
                if (estadoRadicada && ele.children[0].getAttribute('id') != 'id_clasificacion_2') {
                    ele.children[0].checked = false;
                    ele.children[0].disabled = true;
                    ele.classList.remove('active');
                    ele.classList.add('disabled');
                } else {
                    ele.children[0].disabled = false;
                    ele.classList.remove('disabled');
                }
            });

            complejidadNoAplica.children[0].checked = estadoRadicada
            clasificadaNoAplica.children[0].checked = estadoRadicada
            complejidadForm.style.display = estadoRadicada ? 'none' : 'block'
            clasificacionForm.style.display = estadoRadicada ? 'none' : 'block'

            if (estadoRadicada) {
                complejidadNoAplica.classList.add('active');
                clasificadaNoAplica.classList.add('active');
            } else {
                complejidadNoAplica.classList.remove('active');
                clasificadaNoAplica.classList.remove('active');
            }
        }
    },

    actInacLetras: () => {
        $divTiposRit.forEach((ele) => {
            if (ele.style.display != 'none') {
                $chkLetras.checked == true ? ele.classList.add('active') : ele.classList.remove('active');
                ele.children[0].checked = $chkLetras.checked ? true : false;
            }
        });
    },

    // toggleRadicada: () => {
    //     let $radicada = document.getElementById('id_tipos_audiencias_4');
    //     if ($radicada.checked) {
    //         $radicada.checked = false;
    //         $radicada.parentElement.classList.remove('active')
    //     }
    // },

    initialize: () => {

        listBlock.tabla();

        // Evento que desencadena la apertura del formulario
        document.querySelector('.new-block').addEventListener('click', () => {
            listBlock.newblock();
        })

        document.getElementById('selAllLetras').addEventListener('change', (event) => {
            listBlock.actInacLetras();
        });

        // manejo de click en tipos de audiencias
        document.getElementById('id_tipos_audiencias_4').addEventListener('click', () => {
            listBlock.btnRadicada();

        });

        const inactiveRadicada = () => {
            let $radicada = document.getElementById('id_tipos_audiencias_4');
            if ($radicada.checked) {
                $radicada.checked = false;
                $radicada.parentElement.classList.remove('active')
            }
        }
        //preparatoria
        document.getElementById('id_tipos_audiencias_0').addEventListener('click', inactiveRadicada, false);
        // juicio
        document.getElementById('id_tipos_audiencias_1').addEventListener('click', inactiveRadicada, false);
        // especial
        document.getElementById('id_tipos_audiencias_2').addEventListener('click', inactiveRadicada, false);
        // revisión
        document.getElementById('id_tipos_audiencias_3').addEventListener('click', inactiveRadicada, false);

        //manejo de complejidad
        document.getElementById('id_complejidad_juicio_3').addEventListener('click', () => {
            let $divComplejidad = document.getElementById('divComplejidad').querySelectorAll('label');
            $divComplejidad.forEach((ele) => {
                if (ele.children[0].checked != false && ele.children[0].getAttribute('id') != 'id_complejidad_juicio_3') {
                    ele.children[0].checked = false;
                    ele.classList.remove('active')
                }
            });
            $
        });

        const noAplicaComplejidad = () => {
            let $noAplica = document.getElementById('id_complejidad_juicio_3');
            if ($noAplica.checked) {
                $noAplica.checked = false;
                $noAplica.parentElement.classList.remove('active')
            }
        }
        // complejidad fácil
        document.getElementById('id_complejidad_juicio_0').addEventListener('click', noAplicaComplejidad, false);
        // compleijdad semi
        document.getElementById('id_complejidad_juicio_1').addEventListener('click', noAplicaComplejidad, false);
        // complejo
        document.getElementById('id_complejidad_juicio_2').addEventListener('click', noAplicaComplejidad, false);

        // // manejo de clasificación
        // document.getElementById('aplica_cla').addEventListener('click', () => {
        //     let $divClasificacion = document.getElementById('divClasificacion').querySelectorAll('label');
        //     $divClasificacion.forEach((ele) => {
        //         if (ele.children[0].checked != false && ele.children[0].getAttribute('id') != 'aplica_cla') {
        //             ele.children[0].checked = false;
        //             ele.classList.remove('active')
        //         }
        //     });
        //     $
        // });
        //
        // const noAplicaClasificacion = () => {
        //     let $noAplica = document.getElementById('aplica_cla');
        //     if ($noAplica.checked) {
        //         $noAplica.checked = false;
        //         $noAplica.parentElement.classList.remove('active')
        //     }
        // }
        //
        // document.getElementById('caj').addEventListener('click', noAplicaClasificacion, false);
        // document.getElementById('particular').addEventListener('click', noAplicaClasificacion, false);

    },

    eliminar: (id) => {
         Swal.fire({
            showClass: {
                popup: 'animate__animated animate__backInUp',

            },
            hideClass: {
                popup: 'animate__animated animate__backOutDown'
            },
            title: 'Eliminación',
            text: "¿Está seguro que desea eliminar el bloque seleccionado?" + id,
            icon: 'question',
            showCancelButton: true,
            confirmButtonColor: '#3085d6',
            cancelButtonColor: '#d33',
            cancelButtonText: 'No',
            confirmButtonText: 'Si',

        }).then((result) => {
            if (result.isConfirmed) {
                let url = `/agenda/blocks/delete/${id}/`
                $.ajax({
                    method: "POST",
                    url: url,
                    headers: {'X-CSRFToken': csrftoken }
                }).done(function (data) {
                    //alert(data); // imprimimos la respuesta
                    Swal.fire({
                        title: 'Eliminado!',
                        text: 'El registro ha sido eliminado con éxito.',
                        icon: 'success',
                        allowOutsideClick: false,
                        allowEscapeKey: false
                    }).then((result) => {
                        location.reload();
                    });
                }).fail(function () {
                    Swal.fire(
                        'Error!',
                        'La eliminación del registro ha fallado. Intente nuevamente',
                        'error'
                    )
                }).always(function () {

                });
            }
        })
    },

    tabla: () => {
        const table = $('#data').DataTable({
            paging: false,
            ordering: false,
            info: false,
            searching: false,
            responsive: true,
            autoWidth: false,
            destroy: true,
            deferRender: true,
            order: [[0, 'asc']],
            ajax: {
                url: window.location.pathname,
                type: 'POST',
                data: {
                    'action': 'searchdata',
                    'id': criterio_id
                },
                dataSrc: "",
                headers: {
                    'X-CSRFToken': csrftoken
                }
            },
            columns: [
                {"data": "hora_inicio"},
                {"data": "nro_bloques"},
                {"data": "letras_rit"},
                {"data": "tipos_audiencias"},
                {"data": "complejidad_juicio"},
                {"data": "clasificacion"},
                {"data": "id"},
            ],
            columnDefs: [
                {
                    targets: [-2, -3, -4, -5, -6],
                    orderable: false,
                },
                {
                    targets: [-7],
                    render: function (data, type, row) {
                        return `<strong>${row.hora_inicio}</strong>`
                    }
                },
                {
                    targets: [-6],
                    render: function (data, type, row) {
                        const bloque = 15;
                        let hora_fin = moment().set({
                            'hour': row.hora_inicio.split(':')[0],
                            'minute': row.hora_inicio.split(':')[1]
                        }).add(bloque * row.nro_bloques, 'minutes').format('HH:mm')
                        return `<strong>${hora_fin}</strong>
                                (<em class="font-italic text-muted">${row.nro_bloques} bloques</em>)`
                    }
                },
                {
                    targets: [-5],
                    class: 'text-center',
                    render: function (data, type, row) {
                        let letras = row.letras_rit.toString().split(',');
                        let html = '<div class="d-flex flex-nowrap">'
                        letras.forEach((ele) => {
                            html += `<span class="badge badge-info mr-1"> ${ele}</span>`
                        });
                        html += '</div>'
                        return html;
                    }
                },
                {
                    targets: [-4],
                    class: 'text-center',
                    render: function (data, type, row) {
                        let tipos = row.tipos_audiencias.toString().split(',');
                        let html = '<div class="d-flex flex-wrap  justify-content-center">'
                        tipos.forEach((ele) => {
                            let bagdeColor = ele == 'preparatoria' ? 'badge-primary' : ele == 'juicio' ? 'badge-success' :
                                ele == 'especial' ? 'badge-secondary' : ele == 'revision' ? 'badge-info' : 'badge-danger';
                            html += `<span class="badge ${bagdeColor} w-45 mx-1 mb-1"> ${ele}</span>`
                        });
                        html += '</div>'
                        return html;
                    }
                },
                {
                    targets: [-3],
                    class: 'text-center',
                    render: function (data, type, row) {
                        let complejidad = row.complejidad_juicio.toString().split(',');
                        let html = '<div class="d-flex flex-wrap justify-content-center">'
                        complejidad.forEach((ele) => {
                            let bagdeColor = ele == 'facil' ? 'badge-success' : ele == 'semi' ? 'badge-warning' :
                                ele == 'complejo' ? 'badge-danger' : 'badge-secondary';
                            html += `<span class="badge ${bagdeColor} w-45 mx-1 mb-1"> ${ele}</span>`
                        });
                        html += '</div>'
                        return html;
                    }
                },
                {
                    targets: [-2],
                    class: 'text-center',
                    render: function (data, type, row) {
                        let clasif = row.clasificacion.toString().split(',');
                        let html = '<div class="d-flex flex-wrap justify-content-center">'
                        clasif.forEach((ele) => {
                            let bagdeColor = ele == 'CAJ' ? 'badge-success' : ele == 'particular' ? 'badge-warning' : 'badge-secondary';
                            html += `<span class="badge ${bagdeColor} w-45 mx-1 mb-1"> ${ele}</span>`
                        });
                        html += '</div>'
                        return html;
                    }
                },
                {
                    targets: [-1],
                    class: 'text-center',
                    orderable: false,
                    render: function (data, type, row) {
                        let buttons = `<button type="button" class="btn btn-outline-danger rounded-circle m-1 btn-xs" onclick="listBlock.eliminar(${row.id})" ><i class="fas fa-trash-alt"></i></button>`;
                        return buttons;
                    }
                },
            ],

            initComplete: function (settings, json) {
                // alert('Tabla cargada');
            }
        });
    },
}


if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            listBlock.initialize();
        }
    });
} else {
    listBlock.initialize();
}