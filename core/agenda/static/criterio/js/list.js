const listCriterio = {
    initialize: () => {
        document.getElementById('data').className += ' table-sm'
        listCriterio.tabla();


    },

    borrarCriterio: (id) => {

        Swal.fire({
            showClass: {
                popup: 'animate__animated animate__backInUp',

            },
            hideClass: {
                popup: 'animate__animated animate__backOutDown'
            },
            title: 'Eliminación',
            text: "¿Está seguro que desea eliminar el criterio seleccionado?" + id,
            icon: 'question',
            showCancelButton: true,
            confirmButtonColor: '#3085d6',
            cancelButtonColor: '#d33',
            cancelButtonText: 'No',
            confirmButtonText: 'Si',

        }).then((result) => {
            if (result.isConfirmed) {
                let url = `/agenda/criterio/delete/${id}/`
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

        const hora_inicial = (hora) => {
            return hora.substring(0, 5);
        };

        const hora_fin = (hora, block) => {
            let h = hora.split(':');
            const bloque = 15;
            let hora_fin = moment().set({
                'hour': h[0],
                'minute': h[1]
            }).add(bloque * block, 'minutes').format('HH:mm');

            return hora_fin;
        };

        const badgeColor = (items, color) => {
            let html = '';
            item_arr = items.split(',')
            item_arr.forEach((ele) => {
                html += `<span class="badge badge-${color}">${ele}</span> `;
            });
            return html;
        };

        const detalle = (d) => {
            let bloques = JSON.parse(d.bloques);
            let html_detalle = `
            <table class="table table-striped table-sm border my-3">
                <thead class="thead-light">
                   <tr>
                        <th scope="col"><i class="far fa-clock"></i> Hora</th>
                        <th scope="col"><i class="fas fa-cube"></i> Bloques</th>
                        <th scope="col"><i class="fas fa-sort-alpha-down"></i> Tipos RITs</th>
                        <th scope="col"><i class="fas fa-list-ol"></i> Tipos Aud.</th>
                        <th scope="col"><i class="fas fa-list"></i> Complejidad juicio</th>
                        <th scope="col"><i class="fas fa-tasks"></i> Clasificación</th>
                    </tr> 
                </thead>
                <tbody>`;

            if (bloques.length > 0) {
                bloques.forEach((ele) => {
                    html_detalle += `<tr>
                                    <th scope="col">${hora_inicial(ele.fields.hora_inicio)}</th>
                                    <td>${hora_fin(ele.fields.hora_inicio, ele.fields.nro_bloques)}</td>
                                    <td>${badgeColor(ele.fields.letras_rit, 'success')}</td>
                                    <td>${badgeColor(ele.fields.tipos_audiencias, 'info')}</td>
                                    <td>${badgeColor(ele.fields.complejidad_juicio, 'warning')}</td>
                                    <td>${badgeColor(ele.fields.clasificacion, 'danger')}</td>
                                </tr>`
                })
            } else {
                html_detalle += `<tr class="bg-secondary">
                                    <td class="text-center  text-light text-bold" colspan="6">
                                        No existen bloques habilitados para el criterio
                                    </td>
                                 </tr>`

            }
            html_detalle += `</tbody></table>`

            return html_detalle;
        };

        let groupColumn = 0;
        const table = $('#data').DataTable({
            responsive: true,
            autoWidth: false,
            destroy: true,
            deferRender: true,
            order: [[groupColumn, 'asc']],
            ajax: {
                url: window.location.pathname,
                type: 'POST',
                data: {
                    'action': 'searchdata',
                }, //parametros
                dataSrc: "",
                headers: {
                    'X-CSRFToken': csrftoken
                }
            },
            columns: [
                {"data": "tipo"},
                {"data": "nombre"},
                {"data": "creado_por.short_name"},
                {"data": "fecha_creacion.human"},
                {"data": "cant_audiencias"},
                {"data": "id"},
            ],
            columnDefs: [
                {"visible": false, "targets": groupColumn},
                {
                    targets: -2,
                    class: 'text-center',
                    render: function (data, type, row) {

                        let html = `<div class="d-flex align-content-center flex-wrap">
                                        <div class="flex-fill text-right">
                                            <strong class="h5">${row.cant_audiencias}</strong>
                                        </div>
                                         <div class="flex-fill">
                                            <a href="/agenda/blocks/list/${row.id}" 
                                               class="btn btn-warning btn-xs" 
                                               title="Habilitar Bloques">
                                                <i class="fas fa-plus"></i>
                                            </a>
                                         </div> 
                                    </div>`;


                        return html;
                    }

                },
                {
                    targets: [-3, -4],
                    class: 'text-center',


                },
                {
                    targets: [-5],
                    //class: 'text-center',
                    render: function (data, type, row) {
                        return row.nombre.toUpperCase();
                    }

                },
                {
                    targets: [-1],
                    class: 'text-center',
                    orderable: false,
                    render: function (data, type, row) {
                        let buttons = '<span class="btn btn-success btn-xs rounded-circle m-1 details-control" data-toggle="tooltip" title="Ver detalle">' +
                            '<i class="fas fa-eye"></i></span> ';
                        buttons += `<button type="button" class="btn btn-danger btn-xs rounded-circle m-1" onclick="listCriterio.borrarCriterio(${row.id})" data-toggle="tooltip" title="Eliminar Criterio">
                            <i class="fas fa-trash"></i></button> `;
                        return buttons;

                    }
                },
            ],
            "drawCallback": function (settings) {
                var api = this.api();
                var rows = api.rows({page: 'current'}).nodes();
                var last = null;

                api.column(groupColumn, {page: 'current'}).data().each(function (group, i) {
                    if (last !== group) {
                        $(rows).eq(i).before(
                            '<tr class="group bg-gradient-lightblue text-center"><td colspan="6" class="text-bold">' + group + '</td></tr>'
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

        // detalle

        var detailRows = [];
        $('#data tbody').on('click', 'tr td span.details-control', function () {
            var tr = $(this).closest('tr');
            var row = table.row(tr);
            var idx = $.inArray(tr.attr('id'), detailRows);

            if (row.child.isShown()) {
                tr.removeClass('details text-bold bg-success');
                tr.find("td:last-child").removeClass('bg-white')
                tr.find("td span:first-child").removeClass('btn-danger').addClass('btn-success').prop('title', 'Ver detalle')
                tr.find("td span i").removeClass('fas fa-eye-slash').addClass('fas fa-eye')
                row.child.hide(1000);

                // Remove from the 'open' array
                detailRows.splice(idx, 1);
            } else {
                tr.addClass('details text-bold bg-success');
                tr.find("td span:first-child").removeClass('btn-success').addClass('btn-danger').prop('title', 'Ocultar detalle')
                tr.find("td:last-child").addClass('bg-white')
                tr.find("td span i").removeClass('fas fa-eye').addClass('fas fa-eye-slash')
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
            listCriterio.initialize();
        }
    });
} else {
    listCriterio.initialize();
}