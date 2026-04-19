let hoy = new Date()

const filtro = {
    initialize: () => {
        filtro.tabla();

        let select = document.getElementById('id_filtroyear');
        select.addEventListener('change', function () {
            var selectedOption = this.options[select.selectedIndex];
            filtro.tabla(selectedOption.value);
        });

    },
    tabla: (year = hoy.getFullYear()) => {
        let datos = $('#data').DataTable({
            responsive: true,
            autoWidth: false,
            destroy: true,
            deferRender: true,
            processing: true,
            //serverSide: true,
            order: [[3, 'desc']],
            ajax: {
                url: window.location.pathname,
                type: 'POST',
                data: {
                    'action': 'searchdata',
                    'year': year
                }, //parametros
                dataSrc: "",
                headers: {
                    'X-CSRFToken': csrftoken
                },

            },
            columns: [
                {"data": "rit_lectura"},
                {"data": "fecha_veredicto"},
                {"data": "user_juez.short_name"},
                {"data": "lectura_programada"},
                {"data": "sala_veredicto"},
                {"data": "estado_lectura"},
                {"data": "fecha_updated"},
                {"data": "rit_lectura"},
            ],
            columnDefs: [
                {
                    targets: 0,
                    orderable: false
                },
                {
                    targets: [-8],
                    class: 'text-center',
                    render: function (data, type, row) {
                        return `<b>${row.rit_lectura}</b>`

                    }

                },
                {
                    targets: -2,
                    class: 'text-center',
                     render: function (data, type, row) {
                        return row.fecha_updated
                     }

                },
                 {
                    targets: -5,
                    class: 'text-center',
                    render: function (data, type, row) {
                        return row.lectura_programada
                    }

                },
                {
                    targets: [-3],
                    class: 'text-center',
                    render: function (data, type, row) {
                        let estado = `<span class="${row.estado_lectura['color']} text-bold">${row.estado_lectura['estado']}</span>`

                        return estado

                    }

                },
                {
                    targets: [-1],
                    class: 'text-center',
                    orderable: false,
                    render: function (data, type, row) {
                        let buttons = '<a href="/sala/view_lectura/' + row.id + '/" class="btn btn-xs btn-outline-success"><i class="fas fa-eye "></i></a> ';
                        if (user_staff=="True") {
                            buttons += `<button type="button" class="btn btn-xs btn-outline-danger btn-anular" data-id="${row.id}" data-rit="${row.rit_lectura}"><i class="fa fa-trash-alt"></i></button>`
                        }

                        return buttons;
                    }

                },
            ],

            initComplete: function (settings, json) {

            }
        });

        $('#data tbody').on('click', 'tr .btn-anular', function () {
            let id = this.getAttribute('data-id');
            let rit = this.getAttribute('data-rit');
            Swal.fire({
                showClass: {
                    popup: 'animate__animated animate__backInUp',

                },
                hideClass: {
                    popup: 'animate__animated animate__backOutDown'
                },
                title: 'Anulación',
                text: `¿Está seguro que desea anular la lectura en causa RIT ${rit}?`,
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
                            'action': 'anular',
                            'id': id,
                            'year': ''
                        },
                        dataSrc: "",
                        headers: {'X-CSRFToken': csrftoken}
                    }).done(function (data) {
                        filtro.tabla(year)
                        Swal.fire({
                            title: 'Anulado!',
                            text: 'El registro ha sido eliminado con éxito.',
                            icon: 'success',
                            allowOutsideClick: false,
                            allowEscapeKey: false
                        });
                    }).fail(function () {
                        console.log(data)
                        filtro.tabla(year)
                        Swal.fire(
                            'Error!',
                            'La anulación ha fallado. Intente nuevamente',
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
            filtro.initialize();
        }
    });
} else {
    filtro.initialize();
}
