const Toast = Swal.mixin({
    toast: true,
    position: 'top-end',
    showConfirmButton: false,
    timer: 3000,
    timerProgressBar: true,
    didOpen: (toast) => {
        toast.addEventListener('mouseenter', Swal.stopTimer)
        toast.addEventListener('mouseleave', Swal.resumeTimer)
    }
});

const listado = {
    initialize: () => {
        document.getElementById('data').className += ' table-sm'
        listado.tabla();
        let $select = document.getElementById('id_filtroEstado');
        $select.addEventListener('change', function () {
            let selectedOption = this.options[$select.selectedIndex].value;
            listado.tabla(selectedOption);
        });
    },
    tabla: (estado = 1) => {

        $('#data').DataTable({
            responsive: true,
            autoWidth: false,
            destroy: true,
            deferRender: true,
            order: [[3, 'asc']],
            ajax: {
                url: window.location.pathname,
                type: 'POST',
                data: {
                    'action': 'searchdata',
                    'estado': estado
                },
                cache: false,
                dataSrc: "",
                 headers: {
                    'X-CSRFToken': csrftoken
                }
            },
            columns: [
                {"data": "minuta"},
                {"data": "rit"},
                {"data": "parte"},
                {"data": "creado_el.human"},
                {"data": "user.short_name"},
                {"data": "id"}
            ],
            columnDefs: [
                {
                    targets: [-6],
                    class: 'text-center',
                    orderable: false,
                    render: function (data, type, row) {
                        const arrayExt = row.minuta.split(".");
                        let ext = arrayExt[arrayExt.length - 1];
                        const icon = ext === 'doc' || ext === 'docx' ? '<i class="fas fa-file-word text-primary"></i>' : '<i class="far fa-file-pdf text-danger"></i>';
                        return `<a href="${row.minuta}" target="_blank" title="Hacer Click para descargar"  class="btn btn-flat p-0 m-0">${icon}</a>`;
                    }
                },
                {
                    targets: [-4, -3, -2],
                    class: 'text-center',
                },
                {
                    targets: [-5],
                    class: 'text-bold text-center text-uppercase',
                },
                {
                    targets: [-1],
                    class: 'text-center',
                    orderable: false,
                    render: function (data, type, row) {
                        let buttons = ''
                        if (row.estado === 1) {
                            buttons = `<a class="btn rounded-circle btn-outline-success btn-xs btn-flat"
                                onclick="listado.archivar(${row.id})" title="Archivar minuta">
                                <i class="fas fa-archive"></i>
                                </a>`;
                        } else {
                            buttons = `<a class="btn rounded-circle btn-outline-danger btn-xs btn-flat"
                                onclick="listado.eliminar(${row.id})" title="Eliminar minuta">
                                <i class="fas fa-archive"></i>
                                </a>`;
                        }
                        return buttons;
                    }
                },
            ],
            initComplete: function (settings, json) {
                // alert('Tabla cargada');
            }
        });
    },

    archivar: (id) => {
        Swal.fire({
            showClass: {
                popup: 'animate__animated animate__backInUp',

            },
            hideClass: {
                popup: 'animate__animated animate__backOutDown'
            },
            title: 'Archivando Minuta',
            text: '¿Está seguro que desea archivar minuta?',
            icon: 'question',
            showCancelButton: true,
            confirmButtonColor: '#3085d6',
            cancelButtonColor: '#d33',
            confirmButtonText: '<i class="far fa-folder-open"></i> Archivar',
            cancelButtonText: '<i class="far fa-window-close"></i> Cancelar'
        }).then((result) => {
            if (result.isConfirmed) {
                let url = `/sala/minuta/archivar/${id}`;
                $.ajax({
                    method: "GET",
                    url: url,
                }).done(function (data) {
                    /*Swal.fire(
                        'Archivada',
                        'La minuta ha sido archivada correctamente',
                        'success'
                    )*/
                    Toast.fire({
                        icon: 'success',
                        title: 'La minuta ha sido archivada correctamente'
                    });
                    listado.tabla(1);
                }).fail(function (data) {
                    Swal.fire(
                        'Error!',
                        'Error' + data.error,
                        'error'
                    )
                })
            }
        })

    },

    eliminar: (id) => {
        Swal.fire({
            showClass: {
                popup: 'animate__animated animate__backInUp',

            },
            hideClass: {
                popup: 'animate__animated animate__backOutDown'
            },
            title: 'Eliminar Minuta',
            text: '¿Está seguro que desea eliminar minuta?',
            icon: 'question',
            showCancelButton: true,
            confirmButtonColor: '#3085d6',
            cancelButtonColor: '#d33',
            confirmButtonText: '<i class="far fa-trash-alt"></i> Eliminar',
            cancelButtonText: '<i class="far fa-window-close"></i> Cancelar'
        }).then((result) => {
            if (result.isConfirmed) {
                let url = `/sala/minuta/eliminar/${id}`;
                $.ajax({
                    method: "GET",
                    url: url,
                }).done(function (data) {

                    Toast.fire({
                        icon: 'success',
                        title: 'La minuta ha sido eliminada correctamente'
                    })

                    // Swal.fire({
                    //     position: 'top-end',
                    //     title: 'Eliminar',
                    //     text: 'La minuta ha sido eliminada correctamente',
                    //     icon: 'success',
                    //     timer: 3000,
                    //     timerProgressBar: true,
                    // })
                    listado.tabla(2);
                }).fail(function (data) {
                    Swal.fire(
                        'Error!',
                        'Error' + data.error,
                        'error'
                    )
                })
            }
        })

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

