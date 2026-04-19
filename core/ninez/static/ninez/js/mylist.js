const filtro = {
    initialize: () => {
        document.getElementById('data').className += ' table-sm'
        filtro.tabla();

        // let $selFilter = document.getElementsByName("filtroyear");
        // $selFilter.addEventListener("click", () => {
        //     console.log($select.selectedIndex)
        // })
        // let select = document.getElementById('id_filtroyear');
        // select.addEventListener('change', function(){
        //     var selectedOption = this.options[select.selectedIndex];
        //     console.log(selectedOption.value + ': ' + selectedOption.text);
        //     filtro.tabla(selectedOption.value);
        // });
        // document.getElementById('delete').addEventListener('click',function (e) {
        //     e.preventDefault()
        //
        //
        // })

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
            text: "¿Está seguro que desea eliminar el registro seleccionado?",
            icon: 'question',
            showCancelButton: true,
            confirmButtonColor: '#3085d6',
            cancelButtonColor: '#d33',
            cancelButtonText: 'No',
            confirmButtonText: 'Si',

        }).then((result) => {
            if (result.isConfirmed) {
                let url = `/ninez/delete/${id}`
                $.ajax({
                    method: "GET",
                    url: url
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


    enviarWhatsApp: (id) => {
        let fono = ''
        const {value: formValues} = Swal.fire({
            showClass: {
                popup: 'animate__animated animate__backInUp',

            },
            hideClass: {
                popup: 'animate__animated animate__backOutDown'
            },
            title: '<i class="fab fa-whatsapp text-success"></i> Envío por WhatsApp',
            input: 'tel',
            inputAttributes: {
                autocomplete: 'off',
                maxLength: 8,
            },
            inputLabel: 'Ingrese Teléfono',
            inputPlaceholder: 'EJ: 55443322',
            showCancelButton: true,
            confirmButtonColor: '#3085d6',
            cancelButtonColor: '#d33',
            cancelButtonText: '<i class="fas fa-times"></i> Cancelar',
            confirmButtonText: '<i class="fas fa-envelope-open-text"></i> Enviar',
            inputValidator: (value) => {
                const exprReg = /^([2-9]{1})([0-9]{7})$/g
                if (!value) {
                    return 'Debe ingresar un teléfono'
                } else if (!exprReg.test(value)) {
                    return 'No cumple con el formato. Ingrese sólo 8 números'
                } else {
                    fono = value
                }
            }

        }).then((result) => {
            if (result.isConfirmed) {

                let url = `/ninez/send/whatsapp/${id}/${fono}`;
                $.ajax({
                    method: "GET",
                    url: url,
                }).done(function (data) {

                }).fail(function (data) {
                    Swal.fire(
                        'Error!',
                        'Error' + data.error,
                        'error'
                    )
                }).always(function () {

                });
            }
        });

    },

    enviarEmail: async (id) => {
        const {value: email} = await Swal.fire({
            showClass: {
                popup: 'animate__animated animate__backInUp',

            },
            hideClass: {
                popup: 'animate__animated animate__backOutDown'
            },
            title: '<i class="far fa-envelope"></i> Envío a través de correo electrónico',
            input: 'email',
            inputAttributes: {
                autocomplete: 'off',
                maxLength: 100
            },
            inputLabel: 'Ingrese E-mail',
            inputPlaceholder: 'Ej: correo@correo.cl',
            showCancelButton: true,
            confirmButtonColor: '#3085d6',
            cancelButtonColor: '#d33',
            cancelButtonText: '<i class="fas fa-times"></i> Cancelar',
            confirmButtonText: '<i class="far fa-paper-plane"></i> Enviar',
        })

        if (email) {
            let url = `/ninez/send/email/${id}/${email}`;
            $.ajax({
                method: "GET",
                url: url,
            }).done(function (data) {
                Swal.fire(`Enviado a : ${email}`)

            }).fail(function (data) {
                Swal.fire(
                    'Error!',
                    'Error' + data.error,
                    'error'
                )
            });
        }

    },

    tabla: () => {

        const listas = (lista) => {
            $ol = '<ol class="text-sm">'
            lista.forEach((elem) => {
                $ol += `<li>${elem.causal}</li>`;
            })
            $ol += '</ol>'
            return $ol;
        };

        const detalle = (d) => {
            let om = d.objetivos_medida !== '' ? d.objetivos_medida : 'No se indican';

            let html = `
                <div class="d-flex flex-wrap justify-content-between align-content-stretch" id="print${d.id}" >

                    <div class="col-12 text-center ml-1 mr-1">
                        <a href="/ninez/invoice/pdf/${d.id}/" target="_blank" class="btn btn-outline-danger m-1 rounded-circle" rel="tooltip" data-toggle="tooltip"  title="Crear a PDF"><i class="far fa-file-pdf"></i></a>
                        <a href="/ninez/invoice/docx/${d.id}/" target="_blank" class="btn btn-outline-primary m-1 rounded-circle" rel="tooltip" data-toggle="tooltip" title="Crear a WORD"><i class="fas fa-file-word"></i></a>
                        <a href="javascript:filtro.enviarEmail(${d.id})" class="btn btn-outline-dark m-1 rounded-circle" rel="tooltip" data-toggle="tooltip" title="Enviar a correo"><i class="fas fa-envelope-open-text" rel="tooltip" data-toggle="tooltip" title="Enviar por E-mail"></i></a>
                        <a href="javascript:filtro.enviarWhatsApp(${d.id})" class="btn btn-outline-success m-1 rounded-circle" rel="tooltip" data-toggle="tooltip" title="Enviar a WHATSAPP"><i class="fab fa-whatsapp"></i></a>
                    </div>
                    
                    <div class="col-4 p-2">
                        <label class="w-100 pl-2 p-1 bg-gradient-secondary rounded">
                            <i class="fa fa-calendar-check"></i> F. Aud o Resol
                        </label>
                        <h5 class="text-center">${d.fecha_documento.human}</h5>
                    </div>
                    <div class="col-4 p-2">
                        <label class="w-100 pl-2 p-1 bg-gradient-secondary rounded">
                        <i class="fas fa-hospital-user"></i> Tipo de Programa
                        </label>
                        <h5 class="text-center">${(d.linea_accion !== 'Ambulatorio' ? 'No aplica' : d.tipo_programa)}</h5>
                    </div>
                    <div class="col-4 p-2">
                        <label class="w-100 pl-2 p-1 bg-gradient-secondary rounded">
                            <i class="far fa-building"></i> Institución Sugerida
                        </label>
                        <h5 class="text-center">${d.sugerencia != null ? d.sugerencia : 'Ninguna'}</h5>
                    </div>
                    <div class="col-4 p-2">
                        <label class="w-100 pl-2 p-1 bg-gradient-secondary rounded">
                            <i class="fas fa-list-ol"></i> Complejidad
                        </label>
                        <h5 class="text-center">${d.complejidad}</h5>
                    </div>
                    <div class="col-sm-4 col-xs-6 p-2">
                        <label class="w-100 pl-2 p-1 bg-gradient-secondary rounded">
                            <i class="far fa-calendar-alt"></i> Plazo de Intervención
                        </label>
                        <h5 class="text-center">${d.plazo_intervencion}</h5>
                    </div>
                    <div class="col-4 p-2">
                        <label class="w-100 pl-2 p-1 bg-gradient-secondary rounded">
                            <i class="fas fa-calendar-week"></i> Plazo de Informes
                        </label>
                        <h5 class="text-center">${d.plazo_informe} </h5>
                    </div>

                        <div class="col-12 p-2">
                            <label class="pl-2 w-100 p-1 bg-gradient-secondary rounded">
                                <i class="fas fa-crosshairs"></i> Objetivos de Las Medidas
                            </label>
                            <div class="d-flex flex-column w-100 p-1" >
                                <textarea id="x" disabled class="form-control-sm border-0 text-justify" style="min-height: 120px;">${om}</textarea> 
                            </div>
                        </div>

                    <div class="col-6 p-2">
                        <label class="w-100 pl-2 p-1 bg-gradient-secondary rounded">
                            <i class="far fa-list-alt"></i> Causales de Derivación
                        </label>
                                ${listas(d.causales)}
                    </div>
                    <div class="col-6 p-2">
                        <label class="w-100 pl-2 p-1 bg-gradient-secondary rounded">
                            <i class="fas fa-list"></i> Derechos Vulnerados 
                        </label>
                                ${listas(d.derechos_vulnerados)}
                     </div>
                      <div class="col-6 p-2">
                        <label class="w-100 pl-2 p-1 bg-gradient-secondary rounded">
                            <i class="fas fa-tasks"></i> Objetivos Generales
                        </label>
                                ${listas(d.objetivos_generales)}
                    </div>
                    <div class="col-6 p-2">
                        <label class="w-100 pl-2 p-1 bg-gradient-secondary rounded">
                            <i class="fas fa-clipboard-list"></i> Condiciones Individuales 
                        </label>
                                ${d.condiciones_individuales.length > 0 ? listas(d.condiciones_individuales) : '<p class="text-center">No se indican </p>'}
                     </div>
                    <div class="col-12 p-1 mt-1 mb-3 border-bottom border-secondary border-width-2 text-sm text-right">
                        <em class="text-purple">Fecha Ult. Actualización: <b>${d.fecha_actualizacion.human}</b></em> 
                    </div>
                </div>
            `;
            return html;
        };

        //$btnEliminar.addEventListener("click", alert("hola"))
        //$btnEliminar.addEventListener('click', function (e){
        //     e.preventDefault();
        //     alert('hola')
        //     console.log(e.target)
        //});


        let groupColumn = 2;
        let table = $('#data').DataTable({
            responsive: true,
            autoWidth: false,
            destroy: true,
            deferRender: true,
            order: [[groupColumn, 'desc']],
            displayLength: 25,
            ajax: {
                url: window.location.pathname,
                type: 'POST',
                data: {
                    'action': 'mylist',
                    //'year': year
                }, //parametros
                dataSrc: "",
                headers: {
                    'X-CSRFToken': csrftoken
                }
            },
            columns: [
                {"data": "rit"},
                {"data": "nna"},
                {"data": "fecha_documento.iso"},
                {"data": "linea_accion"},
                {
                    "data": null,
                    "class": 'text-center',
                    "orderable": false,
                    "defaultContent": ""
                },
                {"data": "articulo_80bis"},
            ],
            columnDefs: [
                {"visible": false, "targets": groupColumn},
                {
                    targets: [-4, -3],
                    class: 'text-center',
                },
                {
                     targets: [-2],
                     class: 'text-center',
                     orderable: false,
                     render: function (data, type, row) {
                         return row.articulo_80bis
                     }
                },

                {
                    targets: [-1],
                    class: 'text-center',
                    orderable: false,
                    render: function (data, type, row) {
                        let buttons = '<span class="btn btn-success btn-xs rounded-circle m-1 details-control" data-toggle="tooltip" title="Ver detalle">' +
                            '<i class="fas fa-plus"></i></span> ';
                        buttons += '<a href="/ninez/update/' + row.id + '/" class="btn btn-warning text-dark btn-xs rounded-circle m-1" title="Actualizar"><i class="fas fa-edit"></i></a> ';
                        // buttons += '<a href="/ninez/delete/' + row.id + '/" class="btn btn-danger btn-xs rounded-circle m-1" id="btnEliminar"><i class="fas fa-trash-alt"></i></a> ';
                        buttons += '<a class="btn btn-danger btn-xs rounded-circle m-1" onclick="filtro.eliminar(' + row.id + ')" title="Eliminar"><i class="fas fa-trash-alt"></i></a> ';
                        return buttons;
                    }
                },
            ],
            "drawCallback": function (settings) {
                let api = this.api();
                let rows = api.rows({page: 'current'}).nodes();
                let last = null;

                api.column(groupColumn, {page: 'current'}).data().each(function (group, i) {
                    if (last !== group) {
                        $(rows).eq(i).before(
                            '<tr class="group bg-gradient-secondary text-center" data-toggle="tooltip" title="Hacer Click para reordenar">' +
                            '<td colspan="5"><i class="far fa-calendar-plus"></i> ' +
                            'Fecha Aud o Res:   <em class="text-bold text-warning">' + moment(group, 'YYYY-MM-DD').format('DD-MM-YYYY') + '</em>' +
                            '</td></tr>'
                        );

                        last = group;
                    }
                });
            },
            initComplete: function (settings, json) {
                // alert('Tabla cargada');
            }
        });

        // Order by the grouping
        $('#data tbody').on('click', 'tr.group', function () {
            let currentOrder = table.order()[0];
            if (currentOrder[0] === groupColumn && currentOrder[1] === 'desc') {
                table.order([groupColumn, 'asc']).draw();
            } else {
                table.order([groupColumn, 'desc']).draw();
            }
        });

// Detalle
        var detailRows = [];
        $('#data tbody').on('click', 'tr td span.details-control', function () {
            var tr = $(this).closest('tr');
            var row = table.row(tr);
            var idx = $.inArray(tr.attr('id'), detailRows);

            if (row.child.isShown()) {
                tr.removeClass('details text-bold bg-info');
                tr.find("td:last-child").removeClass('bg-white')
                tr.find("td span").removeClass('btn-danger').addClass('btn-success').prop('title', 'Ver detalle')
                tr.find("td span i").removeClass('fas fa-minus').addClass('fas fa-plus')
                row.child.hide(1000);

                // Remove from the 'open' array
                detailRows.splice(idx, 1);
            } else {
                tr.addClass('details text-bold bg-info');
                tr.find("td span").removeClass('btn-success').addClass('btn-danger').prop('title', 'Ocultar detalle')
                tr.find("td:last-child").addClass('bg-white')
                tr.find("td span i").removeClass('fas fa-plus').addClass('fas fa-minus')
                //tr.span.addClass('btn-outline-danger')
                row.child(detalle(row.data())).show('fast');

                // Add to the 'open' array
                if (idx === -1) {
                    detailRows.push(tr.attr('id'));
                }
            }
        });

// On each draw, loop over the `detailRows` array and show any child rows
        table.on('draw', function () {
            $.each(detailRows, function (i, id) {
                $('#' + id + ' td.details-control').trigger('click');
            });
        });


    }


}

if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            filtro.initialize();
        }
    });
} else {
    filtro.initialize();
}
