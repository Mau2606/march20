let format_Date = "dd/mm/yyyy";
let today = moment().format('DD/MM/YYYY');
let $selectMateria = document.querySelector("select[name='filtroMateria']");
let $inputfecha = document.querySelector("input[name='filtroDate']")
let url = '/redes/profesional/add/'
const $h5Title = document.querySelector('#modalForm h5 span')
const $action = document.getElementById('action')

function editarIngreso(datos) {
    $action.value = 'edit'
    $h5Title.innerHTML = '<i class="fas fa-edit"></i> <span>Editar Registro Admisibilidad</span>'
    console.log(datos)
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

        let dt = $('#data').dataTable({
            responsive: true,
            autoWidth: false,
            destroy: true,
            deferRender: true,
            order: [[3, "asc"]],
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
                                        <span class="btn btn-outline-warning btn-xs rounded-circle edit_admisibilidad" data-toggle="modal" data-target="#modalForm"><i class="fas fa-edit"></i></span> 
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
                {
                    targets: [-3],
                    render: function (data, type, row) {
                        let puig = `<div class="d-flex justify-content-center">`;
                        if (row.rit.split("-")[0] == 'F') {
                            color = (row.evaluacion_puig.nombre == 'ALTO' ? 'bg-danger' : row.evaluacion_puig.nombre == 'MEDIO' ? 'bg-warning' : row.evaluacion_puig.nombre == 'BAJO' ? 'bg-success' : 'bg-secondary') + ' font-weight-bolder rounded';
                            puig += `<span class="p-1 ${color} text-white">${row.evaluacion_puig.nombre} </span>`
                        } else {
                            //puig += `<span>${row.evaluacion_puig.nombre}</span>`;
                            puig += `No aplica`;
                        }
                        puig += '</div>'
                        return puig

                    }
                },
                {
                    targets: [-6],
                    class: 'font-weight-bolder',
                },

            ],
            initComplete: function (settings, json) {
                // alert('Tabla cargada');
                //console.log(datos.rows().count())
            }
        });

         $('#data').on('click', 'tr td div span.edit_admisibilidad', function () {
            let tr = $(this).closest('tr');
            console.log(tr);
            let row = dt.row(tr);
            let datos = row.data();
            editarIngreso(datos);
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
