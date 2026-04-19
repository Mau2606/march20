const $selectEstado = document.getElementById('id_filtroEstado');
const $divBtnSubmit = document.getElementById('btn-submit');
const $divChkAll = document.getElementById('divChkAll');

const $selectTipo = document.getElementById('id_tipo');
const $txtOtro = document.getElementById('id_otro');
const $divOtro = document.getElementById('divOtro');

function editarPlazo(datos){
    $action.value = 'edit'
    $h5Title.innerText = "Editar Profesional"

    $run.value = $.formatRut(datos.run_pro)
    $run.setAttribute('readonly', true)

    $nombres.value = datos.nombres
    $apellidos.value = datos.apellidos

    $("#id_institucionId").val(datos.institucionId.id).trigger('change');

    $cargo.value = datos.cargo.id
    $email.value = datos.email
    $fono.value = datos.fono.substring(3)

    url = `/redes/profesional/update/${datos.id}/`

}

const listado = {
    initialize: () => {
        listado.tabla();

        $selectEstado.addEventListener('change', function () {
            let selectedOption = this.options[$selectEstado.selectedIndex];
            listado.tabla(selectedOption.value);
            $divBtnSubmit.style.display = selectedOption.value == 1 ? 'block' : 'none';
        });

        document.querySelectorAll('body form')[0].setAttribute('id', 'form_list_plazo')

        $selectTipo.addEventListener('change', (e) => {
            console.log(e.target.value);
            const selElem = document.querySelectorAll('#divOtro .otro');
            selElem.forEach(ele => {
                ele.style.display = `${e.target.value == 5 ? 'block' : 'none'}`;
            })
            if (e.target.value == 5) {
                $divOtro.style.display = 'block';
                $txtOtro.value = '';
                $divOtro.classList.add('my-3')
            } else {
                $divOtro.style.display = 'none';
                $txtOtro.value = 'otro';
                $divOtro.classList.remove('my-3')
            }
            // console.log($txtOtro.value)
        });

        // $("select[name='tipo']").on('change', function () {
        //     if ($(this).val() === "5") {
        //         $("#id_otro_plazo").val('');
        //         $("#divOtro").show("slow");
        //         $("#id_otro_plazo").focus();
        //     } else {
        //         $("#divOtro").hide("slow");
        //         $("#id_otro_plazo").val('otro');
        //     }
        // });


        $("#chk_all").change(function () {
            $("input:checkbox").prop('checked', $(this).prop("checked"));
        });

    },

    tabla: (estado = 1) => {

        let datos = $('#data').dataTable({
            responsive: true,
            autoWidth: false,
            destroy: true,
            deferRender: true,
            order: [[5, "asc"], [3, "desc"]],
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
                {"data": "estado_revision"},
                {"data": "rit"},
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
                                checkbox += '<div class="icheck-info d-inline">';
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
                    targets: [-2],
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
                    targets: [-5],
                    class: 'text-left',
                    render: function (data, type, row) {
                        return `<span class="font-italic">${row.tipo}</span>`
                    }
                },
                {
                    targets: [-6],
                    class: 'text-left',
                    render: function (data, type, row) {
                        let rit = `
                            <div class="d-flex justify-content-between align-items-center">
                                <span class="text-bold">${row.rit}</span>
                        `;
                        if (row.estado != 'Revisado') {
                            rit += `
                            <button type="button" class="btn btn-sm" title="Editar registro">
                                    <i class="fa fa-edit text-success"></i>
                                </button>
                        `;
                        }

                        rit += `</div>`;

                        return rit
                    }
                }
            ],
            initComplete: function (settings, json) {
                // alert('Tabla cargada');
                //console.log(datos.rows().count())
            }
        });

        $('#data tbody').on('click', 'tr td div button', function () {
            alert("hola")
            let tr = $(this).closest('tr');
            let row = dt.row(tr);
            let datos = row.data()
            editarPlazo(datos);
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

// $(function () {
//     $('[data-toggle="tooltip"]').tooltip();
//
//     $("#chk_all").change(function () {
//         $("input:checkbox").prop('checked', $(this).prop("checked"));
//     });
//     $('#data').DataTable({
//         responsive: true,
//         autoWidth: false,
//         destroy: true,
//         deferRender: true,
//         order: [[5, "asc"], [3, "desc"]],
//         ajax: {
//             url: window.location.pathname,
//             type: 'POST',
//             data: {'action': 'searchdata'}, //parametros
//             dataSrc: "",
//             headers: {
//                 'X-CSRFToken': csrftoken
//             }
//         },
//         columns: [
//             {"data": "rit"},
//             {"data": "tipo"},
//             {"data": "fecha_ingreso"},
//             {"data": "fecha_revision"},
//             {"data": "estado"},
//             {"data": "estado_revision"},
//             {"data": "rit"},
//         ],
//         columnDefs: [
//             {
//                 targets: [-1],
//                 class: 'text-center',
//                 orderable: false,
//                 render: function (data, type, row) {
//                     var checkbox = '';
//                     if (row.estado_revision.ep_estado.includes('Vigente')) {
//                         checkbox += '<span class="text-center text-success">Revisar en <strong></strong>' + row.estado_revision.ep_diferencia + '</strong> día(s)</span>';
//                     } else {
//                         checkbox += '<div class="icheck-warning d-inline">';
//                         checkbox += '<input type="checkbox" name="chk_revision[]" id="chk' + row.id + '" value="' + row.id + '"/>';
//                         checkbox += '<label for="chk' + row.id + '"></label></div>';
//                     }
//                     return checkbox;
//                 }
//
//             },
//             {
//                 targets: [-2],
//                 class: 'text-center',
//                 render: function (data, type, row) {
//                     var estado_revision = '<span class=" fas fa-circle text-' + row.estado_revision.ep_color + '"></span> '
//                     if (!row.estado_revision.ep_estado.includes('Vigente')) {
//                         estado_revision += row.estado_revision.ep_estado + ' (' + row.estado_revision.ep_diferencia + ')</span>';
//                     } else {
//                         estado_revision += row.estado_revision.ep_estado
//                     }
//                     return estado_revision;
//                 }
//
//             },
//         ],
//         initComplete: function (settings, json) {
//             // alert('Tabla cargada');
//         }
//     });
// });