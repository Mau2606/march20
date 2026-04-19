let format_Date = "dd/mm/yyyy";
let today = moment().format('DD/MM/YYYY');
let $selectMateria = document.querySelector("select[name='filtroMateria']");
let $inputfecha = document.querySelector("input[name='filtroDate']")

function editarPlazo(datos) {
    // $action.value = 'edit'
    // $h5Title.innerText = "Editar Profesional"
    //
    // $run.value = $.formatRut(datos.run_pro)
    // $run.setAttribute('readonly', true)
    //
    // $nombres.value = datos.nombres
    // $apellidos.value = datos.apellidos
    //
    // $("#id_institucionId").val(datos.institucionId.id).trigger('change');
    //
    // $cargo.value = datos.cargo.id
    // $email.value = datos.email
    // $fono.value = datos.fono.substring(3)
    //
    // url = `/redes/profesional/update/${datos.id}/`

}

const listado = {
    initialize: () => {
        document.getElementById('data').className += ' table-sm'
        document.getElementById('data').style.fontSize = '12px'
        listado.tabla();

        //console.log($inputfecha.value)
        //console.log($selectMateria.options[$selectMateria.selectedIndex].value)

        $selectMateria.addEventListener('change', (e) => {
            listado.tabla($inputfecha.value, e.target.value)
        })

        document.querySelectorAll('body form input')[0].setAttribute('value', 'derivacion')

        $("#selTodosRit").change(function () {
            $("input:checkbox").prop('checked', $(this).prop("checked"));
        });

    },

    tabla: (fecha = today, materia = '') => {

        let datos = $('#data').dataTable({
            responsive: true,
            autoWidth: false,
            destroy: true,
            deferRender: true,
            //order: [[5, "asc"], [3, "desc"]],
            ajax: {
                url: window.location.pathname,
                type: 'POST',
                data: {
                    'action': 'list',
                    'fecha': fecha,
                    'materia': materia
                }, //parametros
                dataSrc: "",
                headers: {
                    'X-CSRFToken': csrftoken
                }
            },
            columns: [
                {"data": "rit"},
                {"data": "date_add"},
                {"data": "forma_ingreso.nombre"},
                {"data": "evaluacion_puig.nombre"},
                {"data": "id"},
                {"data": "id"},
            ],
            columnDefs: [
                {
                    targets: [-1],
                    class: 'text-center',
                    orderable: false,
                    render: function (data, type, row) {
                        let buttons = `
                                    <div class="d-flex justify-content-around align-items-center">
                                        <span class="btn btn-outline-warning btn-xs rounded-circle edit-pro" data-toggle="modal" data-target="#add_profesional"><i class="fas fa-edit"></i></span> 
                                        <button type="button" class="btn btn-outline-danger btn-xs rounded-circle eliminar" data-id="${row.id}" data-nombre="a"><i class="fas fa-trash"></i></button>
                                    </div>
                                    `;
                        return buttons;
                    }

                },
                {
                    targets: [-2],
                    class: 'text-center',
                    orderable: false,
                    render: function (data, type, row) {
                        let buttons = `
                                    <div class="d-flex justify-content-around align-items-center">
                                        <div class="custom-control custom-switch">
                                            <input type="checkbox" class="custom-control-input" name="chk_derivacion[]" id="customSwitch${row.rit}" value="${row.id}">
                                            <label class="custom-control-label" for="customSwitch${row.rit}"></label>
                                        </div>
                                    </div>
                                    `;
                        return buttons;
                    }

                },

            ],
            initComplete: function (settings, json) {
                // alert('Tabla cargada');
                //console.log(datos.rows().count())
            }
        });

        // $('#data tbody').on('click', 'tr td div button', function () {
        //     alert("hola")
        //     let tr = $(this).closest('tr');
        //     let row = dt.row(tr);
        //     let datos = row.data()
        //     editarPlazo(datos);
        // });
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
