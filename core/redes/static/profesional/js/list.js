const $action = document.getElementById('action')
const $run = document.getElementById('id_run_pro')
const $nombres = document.getElementById('id_nombres')
const $apellidos = document.getElementById('id_apellidos')
const $cargo = document.getElementById('id_cargo')
const $email = document.getElementById('id_email')
const $fono = document.getElementById('id_fono')

let url = '/redes/profesional/add/'
const $h5Title = document.querySelector('#form_profesional h5 span')


function editarProfesional(datos) {
    $action.value = 'edit'
    $h5Title.innerText = "Editar Profesional"

    $run.value = $.formatRut(datos.run_pro)
    $run.setAttribute('readonly', true)

    $nombres.value = datos.nombres
    $apellidos.value = datos.apellidos

    $("#id_institucionId").val(datos.institucionId.id).trigger('change');

    $cargo.value = datos.cargo.id
    $email.value = datos.email

    $fono.value = datos.fono!= null ?datos.fono.substring(3):''

    url = `/redes/profesional/update/${datos.id}/`
}

const profesional = {
    initialize: () => {
        document.getElementById('data').className += ' table-sm'
        document.getElementById('data').style.fontSize = '13px'
        profesional.tabla();
        profesional.formProfesional()
    },
    formProfesional: () => {

        $run.addEventListener('keyup', (e) => {
            e.target.value = toggleMayusMinus(e.target.value, 1)
        });
        $nombres.addEventListener('keyup', (e) => {
            e.target.value = toggleMayusMinus(e.target.value, 1)
        })
        $apellidos.addEventListener('keyup', (e) => {
            e.target.value = toggleMayusMinus(e.target.value, 1)
        })
        $email.addEventListener('keyup', (e) => {
            e.target.value = toggleMayusMinus(e.target.value, 2)
        })

        $('.select2').select2({
            theme: "bootstrap4",
            language: 'es',
            dropdownParent: $('#add_profesional')
        });

        $('#add_profesional').on('hide.bs.modal', function (event) {
            document.getElementById('form_profesional').reset()
            $action.value = 'add'
            url = '/redes/profesional/add/'
            $('.select2').val('').trigger('change');
            $run.removeAttribute('readonly')
        })

        $("#id_run_pro")
            .rut({formatOn: 'keyup', validateOn: 'change'})
            .on('rutInvalido', function () {
                Swal.fire({
                    title: 'Error!',
                    html: 'El RUN ingresado no es válido',
                    icon: 'error'
                });
                $(this).val("").focus()
                return false;
            })
            .on('rutValido', function () {
                $("#preloader_buscar").show()
                $.ajax({
                    method: "POST",
                    url: '/redes/profesional/add/',
                    data: {
                        'action' : 'run_search',
                        'run': $(this).val(),
                    },
                    dataSrc: "",
                    headers: {'X-CSRFToken': csrftoken}
                }).done(function (data) {
                    if(!data.error){
                      editarProfesional(data)
                    }else{
                      console.log("run no existe")
                    }
                    $("#preloader_buscar").hide(1000)
                });
            });
    },
    tabla: () => {
        let dt = $('#data').DataTable({
            responsive: true,
            autoWidth: false,
            destroy: true,
            deferRender: true,
            order: [[1, 'asc']],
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
                {"data": "run_pro"},
                {"data": "nombre_completo"},
                {"data": "cargo.pro"},
                {"data": "institucionId.nombre"},
                {"data": "email"},
                {"data": "fono"},
                {"data": "id"},
            ],
            columnDefs: [
                {
                    targets: [-6, -5, -4],
                    class: 'text-left',
                },
                {
                    targets: -3,
                    class: 'text-left',
                    render: function (data, type, row) {
                        let em = format_emails(row.email, 2)
                        return `<div class="d-flex flex-wrap justify-content-between">
                                    ${em}       
                                   </div>`
                    }
                },
                {
                    targets: -2,
                    class: 'text-left',
                    render: function (data, type, row) {
                        let em = format_phone(row.fono, 2)
                        return `<div class="d-flex flex-wrap justify-content-between">
                                    ${em}       
                                   </div>`
                    }
                },
                {
                    targets: [-7],
                    class: 'text-left text-bold',
                    render: function (data, type, row) {
                        return `<div class="d-flex flex-wrap justify-content-between">${rut_format(row.run_pro)}</div>`
                    }
                },
                {
                    targets: [-1],
                    class: 'text-center',
                    orderable: false,
                    visible: grupo != 'Funcionario' && grupo != 'Consejo Técnico' || staff == 'True' ? true : false,
                    render: function (data, type, row) {
                        let nombre = row.nombres + ' ' + row.apellidos
                        return `<span class="btn btn-outline-success btn-xs rounded-circle edit-pro" data-toggle="modal" data-target="#add_profesional"><i class="fas fa-edit"></i></span> 
                                       <button type="button" class="btn btn-outline-danger btn-xs rounded-circle eliminar" data-id="${row.id}" data-nombre="${nombre}"><i class="fas fa-trash"></i></button>`;

                    }
                },
            ],
            initComplete: function (settings, json) {
                // alert('Tabla cargada');
            }
        });

        $('#data tbody').on('click', 'tr td span.edit-pro', function () {
            let tr = $(this).closest('tr');
            let row = dt.row(tr);
            let datos = row.data()
            editarProfesional(datos)
        });


        $('#data tbody').on('click', 'tr .eliminar', function () {
            let id = this.getAttribute('data-id');
            let nombre = this.getAttribute('data-nombre');
            Swal.fire({
                showClass: {
                    popup: 'animate__animated animate__backInUp',

                },
                hideClass: {
                    popup: 'animate__animated animate__backOutDown'
                },
                title: 'Eliminación',
                text: `¿Está seguro que desea elimnar a ${nombre} del registro de profesionales?`,
                icon: 'question',
                showCancelButton: true,
                confirmButtonColor: '#3085d6',
                cancelButtonColor: '#d33',
                cancelButtonText: 'No',
                confirmButtonText: 'Si',

            }).then((result) => {
                if (result.isConfirmed) {
                    let url = '/redes/profesional/delete/'
                    $.ajax({
                        method: "POST",
                        url: url,
                        data: {
                            'id': id,
                        },
                        dataSrc: "",
                        headers: {'X-CSRFToken': csrftoken}
                    }).done(function (data) {
                        profesional.tabla();
                        Swal.fire({
                            title: 'Eliminado!',
                            text: 'El profesional ha sido eliminado con éxito.',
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
    }
}


if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            profesional.initialize();
        }
    });
} else {
    profesional.initialize();
}