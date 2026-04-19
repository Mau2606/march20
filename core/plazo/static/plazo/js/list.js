const $selectEstado = document.getElementById('id_filtroEstado');
const $divBtnSubmit = document.getElementById('btn-submit')
const $divChkAll = document.getElementById('divChkAll')

const listado = {
    initialize: () => {
        listado.tabla();

        $selectEstado.addEventListener('change', function () {
            let selectedOption = this.options[$selectEstado.selectedIndex];
            listado.tabla(selectedOption.value);
            $divBtnSubmit.style.display = selectedOption.value == 1 ? 'block' : 'none';
        });

        $('[data-toggle="tooltip"]').tooltip();

        $("#chk_all").change(function () {
            $("input:checkbox").prop('checked', $(this).prop("checked"));
        });

    },

    tabla: (estado = 1) => {

        let datos = $('#data').DataTable({
            responsive: true,
            autoWidth: false,
            destroy: true,
            deferRender: true,
            order: [[6, "asc"], [4, "desc"]],
            ajax: {
                url: window.location.pathname,
                type: 'POST',
                data: {
                    'action': 'searchdata',
                    'filtroEstado': estado
                }, //parametros
                dataSrc: "",
                headers: {
                    'X-CSRFToken': csrftoken
                }
            },
            columns: [
                {"data": "rit"},
                {"data": "tipo"},
                {"data": "fecha_ingreso"},
                {"data": "fecha_revision"},
                {"data": "estado"},
                {"data": "ingresado_por.short_name"},
                {"data": "id"},
            ],
            columnDefs: [
                {
                    targets: [-1],
                    class: 'text-center',
                    orderable: false,
                    visible: $selectEstado.options[$selectEstado.selectedIndex].value == 1 ? true : false,
                    render: function (data, type, row) {
                        let checkbox = '';
                        if (row.estado != "Revisado") {
                            if (row.estado_revision.ep_estado.includes('Vigente')) {
                                checkbox += '<span class="text-center text-success">Revisar en <strong></strong>' + row.estado_revision.ep_diferencia + '</strong> día(s)</span>';
                            } else {
                                checkbox += '<div class="icheck-success d-inline">';
                                checkbox += '<input type="checkbox" name="chk_revision[]" id="chk' + row.id + '" value="' + row.id + '"/>';
                                checkbox += '<label for="chk' + row.id + '"></label></div>';
                                $divBtnSubmit.style.display = 'block';
                                $divChkAll.style.display = 'block';
                            }
                        }
                        return checkbox;
                    }

                },
                {
                    targets: [-3],
                    class: 'text-center',
                    render: function (data, type, row) {
                        let estado_revision = `<span class="text-bold" ><i class="fas fa-check-circle text-primary"></i> ${row.estado}</span>`
                        if (row.estado != 'Revisado') {
                            //console.log(row.estado_revision)
                            estado_revision = '<span class=" fas fa-circle text-' + row.estado_revision.ep_color + '"></span> '
                            if (!row.estado_revision.ep_estado.includes('Vigente')) {
                                estado_revision += row.estado_revision.ep_estado + ' (' + row.estado_revision.ep_diferencia + ')</span>';
                            } else {
                                estado_revision += row.estado_revision.ep_estado
                            }
                        }

                        return estado_revision;
                    }

                },
                {
                    targets: [-6],
                    class: 'text-left',
                    render: function (data, type, row) {
                         return `<span class="font-italic">${row.tipo}</span>`
                    }
                },
                {
                    targets: [-7],
                    class: 'text-left',
                    render: function (data, type, row) {
                         return `<span class="text-bold">${row.rit}</span>`
                    }
                }
            ],
            initComplete: function (settings, json) {
                // alert('Tabla cargada');
                //console.log(datos.rows().count())
            }
        });
    }
}


if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            listado.initialize();
        }
    });
} else {
    listado.initialize();
}