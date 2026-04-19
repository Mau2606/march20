
function string_institucion(data) {
    let fono = 'S/I';
    if (typeof (data.fono) !== 'object')
        fono = data.fono.split(',')[0]

    let institucion = data.nombre.toUpperCase();
    institucion += " ubicado en " + data.direccion + ", " + data.comuna.nombre + ", ";
    institucion += "fono: " + fono + ", ";
    let em = data.emails == null ? '' : data.emails.split(',')[0];
    institucion += "email: " + em;


    return institucion;
}

function cardFilePrint(datos) {

    let window_print = window.open('', 'PRINT', 'height=400,width=600');
    window_print.document.write(`
            <html>
                <head>
                    <title>${datos.nombre}</title>
                    <style>
                     @page {
                            size: 8.5in 13in; /* Change from the default size of A4 */
                            margin: 1.0cm 2cm 2.0cm 1.5cm; /* Set margin on each page */
                        }
                    
                    </style>
<!--                    <link rel="stylesheet" href="imprimir.css">-->
                    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-rbsA2VBKQhggwzxH7pPCaAqO46MgnOM80zW1RWuH61DGLwZJEdK2Kadq2F9CUG65" crossorigin="anonymous">
                </head>
                <body>
                    <div class="m-2 border border-secondary" style='background-image: url("/static/img/fondo-logo.png");background-repeat: no-repeat; background-position:center center;'>
                        <table class="table table-striped m-3 border border-secondary" style="width: 96%; font-size: 16px;">
                            <thead>
                                <tr><th class="">
                                        <div class="d-flex justify-content-center align-content-center">
                                            <button type="button" class="btn btn-secondary btn-sm" onclick="print()">
                                                <span>
                                                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-printer" viewBox="0 0 16 16">
                                                        <path d="M2.5 8a.5.5 0 1 0 0-1 .5.5 0 0 0 0 1z"/>
                                                        <path d="M5 1a2 2 0 0 0-2 2v2H2a2 2 0 0 0-2 2v3a2 2 0 0 0 2 2h1v1a2 2 0 0 0 2 2h6a2 2 0 0 0 2-2v-1h1a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-1V3a2 2 0 0 0-2-2H5zM4 3a1 1 0 0 1 1-1h6a1 1 0 0 1 1 1v2H4V3zm1 5a2 2 0 0 0-2 2v1H2a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3a1 1 0 0 1-1 1h-1v-1a2 2 0 0 0-2-2H5zm7 2v3a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1v-3a1 1 0 0 1 1-1h6a1 1 0 0 1 1 1z"/>
                                                    </svg>
                                                </span>
                                            </button>
                                        </div>
                                    </th>
                                    <th>
                                    <div class="w-100">
                                        <img src="/static/img/logo.png" class="float-end" alt="logo"/>
                                    </div>
                                </th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr>
                                    <td class="ml-2"> Institución:</td>
                                    <td class="text-bold my-3">${datos.nombre}</td>
                                </tr>
                                <tr>
                                    <td class="ml-2"> dirección:</td>
                                    <td class="text-bold my-3">${datos.direccion}, ${datos.comuna.nombre} - Región ${datos.comuna.region.nombre}</td>
                                </tr>
                                <tr>
                                    <td class="ml-2"> Teléfonos:</td>
                                    <td class="text-bold my-3">${format_phone(datos.fono)}</td>
                                </tr>
                                <tr>
                                    <td class="ml-2"> Emails:</td>
                                    <td class="text-bold my-3">${format_emails(datos.emails)}</td>
                                </tr>
                                <tr>
                                    <td class="ml-2"> Observaciones</td>
                                    <td class="text-bold my-3" style="height: 500px;">
                                        <hr class="m-4"/><hr class="m-4"/><hr class="m-4"/>
                                        <hr class="m-4"/><hr class="m-4"/><hr class="m-4"/>
                                        <hr class="m-4"/><hr class="m-4"/><hr class="m-4"/>
                                        <hr class="m-4"/><hr class="m-4"/><hr class="m-4"/>
                                        <hr class="m-4"/><hr class="m-4"/><hr class="m-4"/>
                                    </td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                    <div class="d-flex justify-content-center align-content-center mt-3 pt-3">
                        <div class="float-left">
                            <img src="/static/img/logo_march1.png" style="width: 100px;height: 100px;" class="m-2" alt="Logo MARCH">
                        </div>
                        <div class="float-left text-secondary mt-4 ml-3 pl-2">
                            <h4>M A R C H 2.0</h4>
                        </div>
                        
                    </div>
                </body>
            </html>

        `);
    //window_print.document.close(); // necessary for IE >= 10
    //window_print.focus(); // necessary for IE >= 10*/
    //window_print.print();
    //window_print.close();


    return true
}

function detalleInstitucion(d) {

    const competencia = (comunas) => {
        count = 0;
        let lista = `<ul class="list-group list-group-horizontal-sm">`
        comunas.forEach((ele) => {
            lista += `<li class="list-group-item ${comunas.length > 5 ? 'flex-fill' : ''}  list-group-item-success my-1 py-0 px-2"><b>${ele.nombre}</b></li>`
            count++;
            if (count > 4) {
                lista += `</ul><ul class="list-group list-group-horizontal-sm">`
                count = 0;
            }
        })
        lista += `</ul>`
        return lista;
    }


    let html = `
        <div class="table-responsive border border-success border-1 py-3 px-1">
            <table class="table table-borderless w-100">
                <tr>
                    <th class="col-3">Dirección:</th>
                    <td class="col-9"><i class="fas fa-map-pin"></i> ${d.direccion}, ${d.comuna.nombre}  &nbsp; &nbsp;- &nbsp; &nbsp;   
                                        <i class="fas fa-sm fa-map-marker-alt"></i> Región ${d.comuna.region.nombre}</td>
                </tr>
                
                <tr>
                    <th class="col-3">Emails:</th>
                    <td class="text-left col-9">
                        <ul class="list-group list-group-horizontal-md">
                            ${format_emails(d.emails)}
                        </ul>
                    </td>
                </tr>
                <tr>
                    <th class="col-3">Fonos:</th>
                    <td class="text-left col-9"><ul class="list-group list-group-horizontal-md">${format_phone(d.fono)}</ul></td>
                </tr>
                <tr>
                    <th class="col-3">Competencia Territorial:</th>
                    <td class="text-center col-9">${competencia(d.territorio)}</td>
                </tr>
            </table>
        </div>
    `
    return html;
}

function tabla_pro(profesionales) {

    let $datos = '';
    profesionales.forEach((profesional) => {
        $datos += `<tr>
            <td>${profesional.id}</td>
            <td>${profesional.nombre_completo}</td>
            <td>
                <div class="d-flex justify-content-around">
                    ${rut_format(profesional.run_pro)}
                </div>
            </td>
            <td>${profesional.cargo.pro}</td>
            <td>
                <div class="d-flex justify-content-around">
                    <span class="italic text-secondary">${profesional.email}</span> 
                    <button type="button" class="btn btn-link btn-xs copiar far fa-copy pr-2" data-clipboard-text="${profesional.email}"
                </div>
            </td>
            <td>${profesional.fono != null ? profesional.fono : "S/I"}</td>
        </tr>`
    });


    let html = `
        <div class="table-responsive border border-info rounded-bottom-1 py-3 px-1">
            <div class="d-flex justify-content-center align-content-center"><h6 class="text-info text-bold">Listado de profesionales</h6></div>
            <table class="table table-sm table-info caption-top w-100" id="data_pro">
                <thead class="table-light">
                <tr>
                    <th class="hidden">#</th>
                    <th class="text-center"><i class="fas fa-user-graduate"></i> Nombre</th>
                    <th class="text-center"> <i class="fas fa-barcode fa-sm"></i> RUN</th>
                    <th class="text-center"><i class="fa fa-tools fa-sm"></i> Cargo</th>
                    <th class="text-center"><i class="fa fa-envelope fa-sm"></i> E-mail</th>
                    <th class="text-center"><i class="fa fa-mobile-phone fa-sm"></i> Fono</th>
                </tr>
                </thead>
                <tbody class="table-group-divider">${$datos}</tbody>
            </table>
        </div>`;

    return html
}


const institucion = {
    initialize: () => {
        document.getElementById('data').className += ' table-sm'
        document.getElementById('data').style.fontSize = '12px'
        institucion.tabla();
        document.onload = parpadeoText();
    },
    tabla: () => {

        let dt = $('#data').DataTable({
            responsive: true,
            autoWidth: false,
            destroy: true,
            deferRender: true,
            language: {
            "sLoadingRecords": preload,
          },

            order: [[0, 'asc']],
            fixedColumns: {
                right: 1
            },
            ajax: {
                url: window.location.pathname,
                type: 'POST',
                data: {
                    'action': 'searchdata',
                },
                dataSrc: "",
                headers: {
                    'X-CSRFToken': csrftoken
                }
            },
            columns: [
                {"data": "nombre"},
                {"data": "rut_sitfa"},
                {"data": "emails"},
                {"data": "id"},
            ],
            columnDefs: [

                {
                    targets: 0,
                    orderable: false
                },
                {
                    targets: -4,
                    class: 'pl-3 text-uppercase',
                    /*render: function (data, type, row) {

                    }*/
                },
                {
                    targets: -3,
                    class: 'text-uppercase pl-2 pr-1',
                    render: function (data, type, row) {
                        let html = `<div class="d-flex justify-content-around">`;
                        if (row.rut_sitfa !== '') {
                            html += rut_format(row.rut_sitfa);
                        } else {
                            html += `<span class="text-secondary text-sm" title="No Registrado">N/R</span>`;
                        }
                        html += `</div>`
                        return html;
                    }
                },
                {
                    targets: -2,
                    class: 'pl-4',
                    render: function (data, type, row) {
                        let em = row.emails == null ? 'No registrado' : row.emails.split(',')[0];
                        let html = `<div class="d-flex justify-content-between">
                                    <span class="italic text-secondary">${em}</span>`;
                        if (row.emails != null) {
                            html += `<button type="button" class="btn btn-link btn-xs copiar far fa-copy pr-2" data-clipboard-text="${em}"></button>`
                        }
                        html += `</div>`
                        return html;

                    }
                },
                {
                    targets: [-1],
                    class: 'text-center',
                    orderable: false,
                    render: function (data, type, row) {
                        //let nombre = `'${row.nombre}'`
                        let buttons = '<span class="btn btn-outline-dark btn-xs copiar rounded-circle inst_string" data-clipboard-text="' + string_institucion(row) + '" title="Copiar a portapapeles datos para oficio"><i class="far fa-clipboard"></i></span> ';
                        buttons += '<span class="btn btn-outline-success btn-xs rounded-circle details-control"><i class="fas fa-eye"></i></span> ';
                        buttons += '<span class="btn btn-outline-secondary btn-xs rounded-circle print-card"><i class="fas fa-print"></i></span> ';
                        //buttons += `<a href="javascript:tabla_pro(${row.id}, ${nombre}, ${row.nro_pro})" class="btn btn-outline-info btn-xs rounded-circle"><i class="fas fa-user-graduate"></i></a> | `;
                        buttons += `<span class="btn btn-outline-info btn-xs rounded-circle details-pro"><i class="fas fa-user-graduate"></i></span> | `;

                        buttons += `<a href="/redes/institucion/update/${row.id}/" class="btn btn-outline-warning btn-xs rounded-circle"><i class="fas fa-edit"></i></a> `;
                        buttons += `<span class="btn btn-outline-danger btn-xs rounded-circle eliminar-institucion"><i class="fas fa-trash-alt"></i></span>`;
                        return buttons;
                    }
                },
            ],
            initComplete: function (settings, json) {
                // alert('Tabla cargada');
            }
        });

        let detailRows = [];
        $('#data tbody').on('click', 'tr td span.details-control', function () {
            let tr = $(this).closest('tr');
            let row = dt.row(tr);
            let idx = $.inArray(tr.attr('id'), detailRows);

            if (row.child.isShown()) {
                tr.removeClass('details');
                tr.find("td span.details-control").removeClass('btn-outline-danger').addClass('btn-outline-success').prop('title', 'Ver detalle')
                tr.find("td span.details-control i").removeClass('fas fa-eye-slash').addClass('fas fa-eye')
                tr.find("td:first-child").removeClass('text-bold text-success')
                row.child.hide();

                // Remove from the 'open' array
                detailRows.splice(idx, 1);
            } else {
                tr.addClass('details');
                tr.find("td span.details-control").removeClass('btn-outline-success').addClass('btn-outline-danger').prop('title', 'Ocultar detalle')
                tr.find("td span.details-control i").removeClass('fas fa-eye').addClass('fas fa-eye-slash')
                tr.find("td:first-child").addClass('text-bold text-success')
                row.child(detalleInstitucion(row.data())).show();

                // Add to the 'open' array
                if (idx === -1) {
                    detailRows.push(tr.attr('id'));
                }
            }
        });

        $('#data tbody').on('click', 'tr td span.print-card', function () {
            let tr = $(this).closest('tr');
            let row = dt.row(tr);
            let idx = $.inArray(tr.attr('id'), detailRows);
            cardFilePrint(row.data());


        });

        $('#data tbody').on('click', 'tr td span.details-pro', function () {
            let tr = $(this).closest('tr');
            let row = dt.row(tr);
            let idx = $.inArray(tr.attr('id'), detailRows);

            if (row.child.isShown()) {
                tr.removeClass('details');
                tr.find("td span.details-pro").removeClass('btn-outline-danger').addClass('btn-outline-info').prop('title', 'Ver profesionales')
                tr.find("td span.details-pro i").removeClass('fas fa-eye-slash').addClass('fas fa-user-graduate')
                tr.find("td:first-child").removeClass('text-bold text-info')
                row.child.hide();

                // Remove from the 'open' array
                detailRows.splice(idx, 1);
            } else {
                datos = row.data()
                if (datos.profesionales.length == 0) {
                    Swal.fire({
                        icon: 'info',
                        title: datos.nombre.toUpperCase(),
                        text: 'No existen profesionales registrados',
                    })
                    return false;
                }
                tr.addClass('details');
                tr.find("td span.details-pro").removeClass('btn-outline-info').addClass('btn-outline-danger').prop('title', 'Ocultar detalle')
                tr.find("td span.details-pro i").removeClass('fas fa-user-graduate').addClass('fas fa-eye-slash')
                tr.find("td:first-child").addClass('text-bold text-info')

                row.child(tabla_pro(datos.profesionales)).show();

                $('#data_pro').DataTable({
                    //scrollY: 300,
                    //scrollX: true,
                    //dom: '<"top"ip><"rt<"bottom"l><"clear">',
                    dom: '<"d-flex flex-wrap align-items-center justify-content-md-between justify-content-sm-center m-1"if>' +
                        '<"clearfix">' +
                        't' +
                        '<"clearfix">' +
                        '<"d-flex flex-wrap align-items-center justify-content-center p-1"p>' +
                        '<"clearfix">',
                    order: [[1, 'asc']],
                    columnDefs: [
                        {
                            targets: 0,
                            orderable: false,
                            visible: false

                        },
                        {
                            targets: [2, 4, 5],
                            orderable: false
                        }
                    ],
                });

                // Add to the 'open' array
                if (idx === -1) {
                    detailRows.push(tr.attr('id'));
                }
            }
        });

        $('#data tbody').on('click', 'tr td span.eliminar-institucion', function () {
            let tr = $(this).closest('tr');
            let row = dt.row(tr);
            let datos = row.data();
            id = datos.id;
            nombre = datos.nombre;

            Swal.fire({
                showClass: {
                    popup: 'animate__animated animate__backInUp',

                },
                hideClass: {
                    popup: 'animate__animated animate__backOutDown'
                },
                title: 'Eliminación',
                text: `¿Está seguro que desea elimnar la institución ${nombre} ?`,
                icon: 'question',
                showCancelButton: true,
                confirmButtonColor: '#3085d6',
                cancelButtonColor: '#d33',
                cancelButtonText: 'No',
                confirmButtonText: 'Si',

            }).then((result) => {
                if (result.isConfirmed) {
                    let url = '/redes/institucion/delete/'
                    $.ajax({
                        method: "POST",
                        url: url,
                        data: {
                            'id': id,
                        },
                        dataSrc: "",
                        headers: {'X-CSRFToken': csrftoken}
                    }).done(function (data) {

                        Swal.fire({
                            title: 'Eliminado!',
                            text: 'La institución ha sido eliminado con éxito.',
                            icon: 'success',
                            allowOutsideClick: false,
                            allowEscapeKey: false
                        });
                        setTimeout(() => {
                            location.reload();
                        }, 2000)

                    }).fail(function (data) {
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

        // On each draw, loop over the `detailRows` array and show any child rows
        dt.on('draw', function () {
            $.each(detailRows, function (i, id) {
                $('#' + id + ' td.details-control').trigger('click');
            });
        });
    }
}


if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            institucion.initialize();
        }
    });
} else {
    institucion.initialize();
}