let $selTipoSala = document.getElementById('selTipoSala');
let $selCriterio = document.getElementById('selCriterio');
let $tbCriterio = document.getElementById('divTbCriterio')
let $btnGuardar = document.getElementById('btnGuardar');
let $btnAbrirSala = document.getElementById('btnModelOpen');
let $fechaVisual = document.getElementById('emFecha');
let $salaVisual = document.getElementById('emSala');
let historiaBloques = [];
let seltipoSalas = [];
let selCriterios = [];
let tbDia = ''
let fecha = '';
let sala = 0;
let hoy = moment().format('YYYY-MM-DD');

function addHistory(historia) {
    historia.forEach((ele) => {
        historiaBloques.push(ele)
    })
}

const cargarCriterios = {
    iniciar: () => {
        cargarCriterios.cargar();

        $selTipoSala.addEventListener('change', (e) => {
            $tbCriterio.style.display = 'none';
            $btnGuardar.style.display = 'none';

            cargarCriterios.cargar(e.target.value);
        });
        $selCriterio.addEventListener('change', (e) => {
            if (e.target.value != '') {
                cargarCriterios.tablaCriterios(e.target.value);
                $tbCriterio.style.display = 'block'
            } else {
                $tbCriterio.style.display = 'none'
            }

        });

    },

    tablaCriterios: (id_criterio) => {

        let tbCriterio = $('#tbCriterio').DataTable({
            responsive: true,
            autoWidth: false,
            destroy: true,
            deferRender: true,
            paging: false,
            ordering: false,
            searching: false,
            info: false,
            ajax: {
                url: window.location.pathname,
                type: 'POST',
                data: {
                    'action': 'search_blocks',
                    'id_criterio': id_criterio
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
            ],
            columnDefs: [
                {
                    targets: [0],
                    class: 'text-center',
                    render: function (data, type, row) {
                        let html = `<strong>${row.hora_inicio}</strong><input name="hora_inicio[]" type="hidden" value="${row.hora_inicio}"/>`;
                        return html
                    },
                },
                {
                    targets: [1],
                    class: 'text-center',
                    render: function (data, type, row) {
                        let html = `<span class="text-center">${row.nro_bloques}</span> <input name="nro_bloques[]" type="hidden" value="${row.nro_bloques}"/>`;
                        return html
                    },
                },
                {
                    targets: [2],
                    class: 'text-center',
                    render: function (data, type, row) {
                        let html = `<span class="text-center">${badgeColorItem(row.letras_rit, 'success')}</span><input name="letras_rit[]" type="hidden" value="${row.letras_rit}"/>`;
                        return html
                    },
                },
                {
                    targets: [3],
                    class: 'text-center',
                    render: function (data, type, row) {
                        let html = `<span class="text-center">${badgeColorItem(row.tipos_audiencias, 'info')}</span>
                                    <input name="tipos_audiencias[]" type="hidden" value="${row.tipos_audiencias}"/>`;
                        return html
                    },
                },
                {
                    targets: [4],
                    class: 'text-center',
                    render: function (data, type, row) {
                        let html = `<span class="text-center">${badgeColorItem(row.complejidad_juicio, 'warning')}</span>
                                    <input name="complejidad_juicio[]" type="hidden" value="${row.complejidad_juicio}"/>`;
                        return html
                    },
                },
                {
                    targets: [5],
                    class: 'text-center',
                    render: function (data, type, row) {
                        let html = `<span class="text-center">${badgeColorItem(row.clasificacion, 'danger')}</span>
                                    <input name="clasificacion[]" type="hidden" value="${row.clasificacion}"/>`;
                        return html
                    },
                },
            ],
            initComplete: function (settings, json) {
                // alert('Tabla cargada');
                $btnGuardar.style.display = tbCriterio.rows().count() > 0 ? 'block' : 'none';
            }

        });

    },

    cargar: (sala = '') => {
        if (sala == '') {
            criterios.forEach((ele) => {
                seltipoSalas.push(ele.tipo)
                selCriterios.push({'id': ele.id, 'nombre': ele.nombre, 'tipo': ele.tipo})
            })
            seltipoSalas = Array.from(new Set(seltipoSalas));
            seltipoSalas.forEach((ele) => {
                cargarCriterios.agregarElemento(ele, ele, $selTipoSala)
            });
            selCriterios.forEach((ele) => {
                if (ele.tipo == $selTipoSala.value)
                    cargarCriterios.agregarElemento(ele.id, ele.nombre, $selCriterio);
            })

        } else {
            cargarCriterios.limpiarSelect($selCriterio);
            cargarCriterios.agregarElemento('', 'Seleccione Criterio', $selCriterio)
            selCriterios.forEach((ele) => {
                if (ele.tipo == sala)
                    cargarCriterios.agregarElemento(ele.id, ele.nombre, $selCriterio);
            })
        }

    },

    agregarElemento: (id, valor, select) => {
        const option = document.createElement('option');
        option.value = id;
        option.text = valor;
        select.appendChild(option);
    },

    limpiarSelect: (select) => {
        for (let i = select.options.length; i >= 0; i--) {
            select.remove(i);
        }
    },
}

const tabla = {
    initialize: () => {
        cargarCriterios.iniciar();
        tabla.calendario();

        document.getElementById('btnConsultar').addEventListener('click', (e) => {
            e.preventDefault();
            $btnAbrirSala.style.display = 'none'
            fecha = document.getElementById('fecha_audiencia').value
            let radios = document.getElementsByName('sala');
            sala = 0;
            radios.forEach((radio) => {
                if (radio.checked) {
                    sala = radio.value
                }
            });
            if (sala == 0) {
                Swal.fire(
                    'Error!',
                    'Debe seleccionar una sala',
                    'error'
                )
                return false
            }

            document.getElementById('divTabla').style.display = 'block';
            $fechaVisual.innerHTML = `Día <span class="text-bold">${fecha}</span>`
            $salaVisual.innerHTML = `Sala <span class="text-bold">${sala}</span>`
            tabla.tablaDiaSala(fecha, sala);
        });

        $btnAbrirSala.addEventListener('click', (e) => {
            $tbCriterio.style.display = 'none';
            $btnGuardar.style.display = 'none';
            console.log(sala)

            document.getElementById('spSala').innerText = sala
            document.getElementById('spDia').innerText = fecha

            document.getElementsByName('criSala')[0].value = sala
            document.getElementsByName('criDia')[0].value = moment(fecha, 'DD/MM/YYYY').format('YYYY-MM-DD')

            $('#modalOpenRoom').modal();
        });

    },

    calendario: () => {
        $('input[name="fecha"]').datepicker({
            //uiLibrary: 'bootstrap4',
            //iconsLibrary: 'fontawesome',
            locale: 'es-es', // español
            format: format_Date,
            calendarWeeks: false,
            disableDaysOfWeek: [0],
            weekStartDay: 1,
            showOtherMonths: false,
            selectOtherMonths: true,
            modal: true,
            header: true, // muestra el encabezado
            footer: false,
            value: today, // establece la fecha de hoy
            disableDates: feriados,
            //minDate: moment().subtract(15, 'd').format('DD/MM/YYYY'),

        });
    },

    tablaDiaSala: (fecha, sala) => {
        let groupColumn = 8;
        let visible = false;
        let fecha_sel = moment(fecha, 'DD-MM-YYYY').format('YYYY-MM-DD')
        tbDia = $('#tbSala').DataTable({
            responsive: true,
            autoWidth: false,
            destroy: true,
            deferRender: true,
            paging: false,
            ordering: false,
            searching: false,
            info: false,
            order: [[groupColumn, 'asc']],
            ajax: {
                url: window.location.pathname,
                type: 'POST',
                data: {
                    'action': 'search_day',
                    'fecha': fecha,
                    'sala': sala
                },
                dataSrc: "",
                headers: {
                    'X-CSRFToken': csrftoken
                }
            },
            columns: [
                {"data": "id"},
                {"data": "hora_inicial"},
                {"data": "estado_bloque"},
                {"data": "rit"},
                {"data": "letras_rit"},
                {"data": "tipos_audiencias"},
                {"data": "complejidad_juicio"},
                {"data": "clasificacion"},
                {"data": "tipo_sala"},
                {"data": "tipo_audiencia_prog"},
                {"data": "criterios_solicitud"},
                {"data": "user_creation.short_name"},
                {"data": "user_updated.short_name"},
            ],
            columnDefs: [
                {"visible": false, "targets": groupColumn},
                {
                    "targets": [9, 10, 11, 12],
                    visible: !visible,
                    searchable: false,

                },
                {
                    "targets": [4, 5, 6, 7],
                    visible: visible,
                    searchable: false,
                },
                {
                    targets: [0],
                    class: 'text-left align-middle',
                    render: function (data, type, row) {
                        let html = ''
                        let candado = row.estado_bloque == 'Disponible' ? 'fa-lock text-danger' : row.estado_bloque == 'Bloqueado' ? 'fa-lock-open text-success' : 'fa-lock text-secondary';
                        let activo = row.estado_bloque != 'Asignado' && row.estado_bloque != 'Reservado';
                        //console.log(row.historia)
                        if (fecha_sel > hoy) {
                            html += `<button type="button" class="btn btn-xs p-0 btn-estado" data-id="${row.id}" 
                                        data-estado=${row.estado_bloque} data-toggle="tooltip" 
                                        title="Abrir/Cerrar Bloque" ${(!activo) ? 'disabled' : ''}><span class="fas ${candado} fa-2xs"></span></button>`
                        }
                        addHistory(row.historia)
                        html += `<button type="button" class="btn btn-xs pl-1 btn-history" 
                                       data-history="${row.id}" data-toggle="tooltip"
                                       title="Historia del Bloques"><span class="fas fa-list text-secondary fa-2xs"></span></button>`
                        return html;
                    },
                },
                {
                    targets: [1],
                    class: 'text-center align-middle',
                    render: function (data, type, row) {
                        return `<strong>${row.hora_inicial}</strong>`;
                    },
                },
                {
                    targets: [2],
                    class: 'text-center align-middle',
                    render: function (data, type, row) {
                        let textColor = row.estado_bloque == "Disponible" ? 'text-success' : row.estado_bloque == "Asignado" ? ' text-primary text-bold' : '';
                        return `<em class="${textColor}">${row.estado_bloque}</em>`;
                    },
                },
                {
                    targets: [3],
                    class: 'text-left align-middle',
                    render: function (data, type, row) {
                        let rit = row.rit == null ? '-' : row.rit;
                        let html = `<div class="d-flex flex-wrap justify-content-between">
                                        <span class="text-bold">${rit}</span>`
                        if (row.estado_bloque != 'Bloqueado' && row.estado_bloque != 'Reservado') {
                            if (fecha_sel > hoy) {
                                html += `<div class="text-right">`
                                if (row.rit == null) {
                                    html += `<button type="button" class="btn btn-xs p-0 btn-agregar" 
                                                    data-id="${row.id}" data-rit="${row.rit}" data-sala="${row.sala}"
                                                    data-fecha="${row.fecha_audiencia}" data-hora="${row.hora_inicial}" 
                                                    title="agregar RIT">
                                                <span class="fas fa-pencil-alt fa-2xs text-primary"></span>
                                             </button>`
                                } else {
                                    html += `<button type="button" class="btn btn-xs p-0 btn-eliminar" 
                                                    data-id="${row.id}" data-rit="${row.rit}"
                                                    title="eliminar RIT">
                                                <span class="far fa-times-circle fa-2xs text-danger"></span>
                                             </button>`
                                }
                                html += `</div>`
                            }
                        }
                        html += `</div>`
                        return html;
                    },
                },
                {
                    targets: [4],
                    class: 'text-center align-middle',
                    render: function (data, type, row) {
                        return badgeColorItem(row.letras_rit, 'success');
                    },
                },
                {
                    targets: [5],
                    class: 'text-left align-middle',
                    render: function (data, type, row) {
                        return badgeColorItem(row.tipos_audiencias, 'info');
                    },
                },
                {
                    targets: [6],
                    class: 'text-left align-middle',
                    render: function (data, type, row) {
                        return badgeColorItem(row.complejidad_juicio, 'warning');
                    },
                },
                {
                    targets: [7],
                    class: 'text-left align-middle',
                    render: function (data, type, row) {
                        return badgeColorItem(row.clasificacion, 'danger');
                    },
                },
                {
                    targets: [9],
                    class: 'text-left align-middle',
                    render: function (data, type, row) {

                        return row.tipo_audiencia_prog != '' ? row.tipo_audiencia_prog : 'S/I';
                    },
                },
                {
                    targets: [10],
                    class: 'text-left align-middle',
                    render: function (data, type, row) {

                        return row.criterios_solicitud != '' ? row.criterios_solicitud : 'S/I';
                    },
                },
                {
                    targets: [11],
                    class: 'text-center align-middle',
                    render: function (data, type, row) {

                        return `<strong>${row.user_creation.short_name}</strong>`
                    },
                },
                {
                    targets: [12],
                    class: 'text-center align-middle',
                    render: function (data, type, row) {

                        return row.user_updated.short_name == 'S/I' ? row.user_updated.short_name : `<strong>${row.user_updated.short_name}</strong>`
                    },
                },

            ],
            "drawCallback": function (settings) {
                var api = this.api();
                var rows = api.rows({page: 'current'}).nodes();
                var last = null;

                api.column(groupColumn, {page: 'current'}).data().each(function (group, i) {
                    if (last !== group) {
                        $(rows).eq(i).before(
                            '<tr class="group bg-gradient-lightblue text-center"><td colspan="8" class="text-bold">' + group + '</td></tr>'
                        );
                        last = group;
                    }
                });
            },
            initComplete: function (settings, json) {
                if (fecha_sel < hoy) {
                    $btnAbrirSala.style.display = 'none'
                } else if (tbDia.rows().count() > 0) {
                    $btnAbrirSala.style.display = 'none'
                } else {
                    $btnAbrirSala.style.display = 'block'
                }
                //$btnAbrirSala.style.display = fecha_sel <= hoy ? 'none' : 'block';
                //$btnAbrirSala.style.display = tbDia.rows().count() > 0 ? 'none' : 'block';
            },

        });

        $('#tbSala tbody').on('click', 'tr .btn-history', function () {
            let td_historia ='';
            let id = this.getAttribute('data-history');
            let historia = historiaBloques.filter((ele) => {
                return ele.id == id
            })

            historia.forEach((ele)=>{
                td_historia += `<tr>
                                    <td>${ele.history_date}</td><td>${ele.estado}</td><td>${ele.user}</td>
                                    <td>${ele.ip}</td><td>${ele.sala}</td><td>${ele.fecha_audiencia}</td>
                                    <td>${ele.hora}</td><td>${ele.rit}</td><td>${ele.tipo_audiencia}</td>
                                    <td>${ele.juez_radicado}</td><td>${ele.ct_radicado}</td>
                                </tr>`
            })

            Swal.fire({
                showClass: {
                    popup: 'animate__animated animate__backInUp',

                },
                hideClass: {
                    popup: 'animate__animated animate__backOutDown'
                },
                title: '<strong>Historial</strong>',
                width: 1000,
                //icon: 'info',
                html:
                    `
                    <div class="table-responsive">
                     <table class="table table-sm">
                        <thead>
                            <tr>
                                <th scope="col">fecha Estado</th>
                                <th scope="col">estado</th>
                                <th scope="col">Usuario</th>
                                <th scope="col">IP</th>
                                <th scope="col">Sala</th>
                                <th scope="col">fecha Aud.</th>
                                <th scope="col">hora</th>
                                <th scope="col">RIT</th>
                                <th scope="col">Tipo Aud.</th>
                                <th scope="col">Juez</th>
                                <th scope="col">C.T.</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${td_historia}
                        </tbody>
                    </table>
                    </div>`,
                showCloseButton: true,
                showCancelButton: true,
                showConfirmButton: false,
                focusCancel: true,
                cancelButtonText:
                    '<i class="fa fa-times"></i> Cerrar',

            })

        });

        $('#tbSala tbody').on('click', 'tr .btn-estado', function () {
            let id = this.getAttribute('data-id');
            let estado = this.getAttribute('data-estado');
            console.log(estado)

            Swal.fire({
                showClass: {
                    popup: 'animate__animated animate__backInUp',

                },
                hideClass: {
                    popup: 'animate__animated animate__backOutDown'
                },
                title: 'Bloqueo',
                text: `¿Está seguro que desea bloquear el set de bloques seleccionado?`,
                icon: 'question',
                showCancelButton: true,
                confirmButtonColor: '#3085d6',
                cancelButtonColor: '#d33',
                cancelButtonText: 'No',
                confirmButtonText: 'Si',

            }).then((result) => {
                if (result.isConfirmed) {
                    $.ajax({
                        method: "POST",
                        data: {
                            'action': 'state_block',
                            'id': id,
                        },
                        dataSrc: "",
                        headers: {'X-CSRFToken': csrftoken}
                    }).done(function (data) {
                        tabla.tablaDiaSala(fecha, sala)
                        Swal.fire({
                            title: 'Eliminado!',
                            text: 'El Bloqueo se ha realizado con éxito',
                            icon: 'success',
                            allowOutsideClick: false,
                            allowEscapeKey: false
                        });
                    }).fail(function () {
                        console.log(data)
                        Swal.fire(
                            'Error!',
                            'La Operación ha fallado. Intente nuevamente',
                            'error'
                        )
                    });
                }
            })

        });

        $('#tbSala tbody').on('click', 'tr .btn-eliminar', function () {
            let id = this.getAttribute('data-id');
            let rit = this.getAttribute('data-rit');
            Swal.fire({
                showClass: {
                    popup: 'animate__animated animate__backInUp',

                },
                hideClass: {
                    popup: 'animate__animated animate__backOutDown'
                },
                title: 'Eliminación',
                text: `¿Está seguro que desea desprogramar la causa RIT ${rit}?`,
                icon: 'question',
                showCancelButton: true,
                confirmButtonColor: '#3085d6',
                cancelButtonColor: '#d33',
                cancelButtonText: 'No',
                confirmButtonText: 'Si',

            }).then((result) => {
                if (result.isConfirmed) {
                    $.ajax({
                        method: "POST",
                        data: {
                            'action': 'rem_rit',
                            'id': id,
                        },
                        dataSrc: "",
                        headers: {'X-CSRFToken': csrftoken}
                    }).done(function (data) {
                        tabla.tablaDiaSala(fecha, sala)
                        Swal.fire({
                            title: 'Eliminado!',
                            text: 'El registro ha sido eliminado con éxito.',
                            icon: 'success',
                            allowOutsideClick: false,
                            allowEscapeKey: false
                        });
                    }).fail(function () {
                        console.log(data)
                        Swal.fire(
                            'Error!',
                            'La eliminación del registro ha fallado. Intente nuevamente',
                            'error'
                        )
                    });
                }
            })

        });

        $('#tbSala tbody').on('click', 'tr .btn-agregar', function () {
            let id = this.getAttribute('data-id');
            let rit = this.getAttribute('data-rit');
            let sala = this.getAttribute('data-sala');
            let fecha_audiencia = this.getAttribute('data-fecha');
            let hora = this.getAttribute('data-hora');

            document.querySelectorAll("#fmrAddRIT [name='id']")[0].value = id;
            document.querySelectorAll('#infoRIT h4 span')[0].innerText = sala;
            document.querySelectorAll('#infoRIT h4 span')[1].innerText = moment(fecha_audiencia, 'YYYY-MM-DD').format('DD-MM-YYYY');
            document.querySelectorAll('#infoRIT h4 span')[2].innerText = hora;
            modalRIT.modal();

        });


    },

    tablaDiaVisible: (tb) => {
        const col4 = tb.column(4);
        const col5 = tb.column(5);
        const col6 = tb.column(6);
        const col7 = tb.column(7);
        const col9 = tb.column(9);
        const col10 = tb.column(10);
        const col11 = tb.column(11);
        const col12 = tb.column(12);

        // Toggle the visibility
        col4.visible(!col4.visible());
        col5.visible(!col5.visible());
        col6.visible(!col7.visible());
        col7.visible(!col7.visible());
        col9.visible(!col9.visible());
        col10.visible(!col10.visible());
        col11.visible(!col11.visible());
        col12.visible(!col12.visible());
    }


}


if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            tabla.initialize();
        }
    });
} else {
    tabla.initialize();
}