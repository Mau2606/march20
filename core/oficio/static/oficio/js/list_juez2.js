let detailRows = [];
const $action = document.getElementById('action')
let url = '/oficio/add_juez2/'
const $nombres = document.getElementById('id_nombres')
const $apellido1 = document.getElementById('id_apellido1')
const $apellido2 = document.getElementById('id_apellido2')
const $divActivo = document.getElementById('div_activo')
const $lblactivo = document.getElementById('lbl_activo')
const $h5Title = document.querySelector('#form_juez h5 span')
const $activo = document.getElementById('id_activo')


function detalleJuez(d) {
    let html = `
        <ul class="list-group list-group-flush w-100 border border-warning p-2">
            <li class="list-group-item p-1 ">
                <div class="float-left font-italic w-25">Juez</div>
                <div class="float-left text-bold w-25">${d.nombre_completo}</div> 
            </li>
            <li class="list-group-item p-1">
                <div class="float-left font-italic w-25">Activo</div>
                 <div class="float-left text-bold text-${d.activo === true ? 'success' : 'danger'} w-25">${d.activo === true ? 'SI' : 'NO'}</div>
            </li>
            <li class="list-group-item p-1">
                <div class="float-left font-italic w-25">Fecha ingreso</div>
                <div class="float-left text-bold w-25">${d.fecha_created}</div>     
                <div class="float-left font-italic w-25">Ingresado por</div>
                <div class="float-left text-bold w-25">${d.user_created}</div>   
            </li>
             <li class="list-group-item p-1">
                <div class="float-left font-italic w-25">Fecha Ult. Actualización</div>
                <div class="float-left text-bold w-25">${d.fecha_updated}</div>     
                <div class="float-left font-italic w-25">Actualizado por</div>
                <div class="float-left text-bold w-25">${d.user_updated}</div>   
            </li>
<!--            <li class="list-group-item p-1">-->
<!--                <div class="float-left font-italic w-100 text-center my-2">-->
<!--                    <button type="button" class="btn btn-sm btn-outline-info"><i class="fas fa-edit"></i></button>-->
<!--                    <button type="button" class="btn btn-sm btn-outline-danger"><i class="fas fa-trash-alt"></i></button>-->
<!--                </div>-->
<!--            </li>-->
`


    html += `</ul>`

    return html;
}


const jueces = {

    initialize: () => {
        $divActivo.style.display = $action.value === 'add'?'none':'block';
        jueces.tabla()
        jueces.formJuez()

    },

    formJuez: () => {


        $activo.addEventListener('change',()=>{
            $lblactivo.innerHTML = $activo.checked?'Activo':'Inactivo';
        })


    },


    tabla: () => {
        let dt = $('#data').DataTable({
            responsive: true,
            autoWidth: false,
            destroy: true,
            deferRender: true,
            pageLength: 25,

            //processing: true,
            //serverSide: true,
            // order: [[0, 'desc']],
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
                {"data": "id"},
                {"data": "nombre_completo"},
                {"data": "activo"},
                {"data": "user_updated"},
                {"data": "fecha_updated"},
                {"data": "id"},
            ],
            columnDefs: [
                {
                    targets: [0],
                    visible: false,
                    searchable: false,
                },
                {
                    targets: [-2, -3],
                    orderable: false,
                    class: 'text-center',
                },
                {
                    targets: [-4],
                    class: 'text-center',
                    orderable: false,
                    render: function (data, type, row) {
                        let activo = `
                        <span class="text-bold text-${row.activo === true ? 'success' : 'danger'}">
                            ${row.activo === true ? 'SI' : 'NO'}
                        </span>
                        `
                        return activo

                    }
                },
                {
                    targets: [-1],
                    class: 'text-center',
                    orderable: false,
                    render: function (data, type, row) {
                        let buttons = `<span class="btn btn-outline-success btn-xs rounded-circle details-juez mr-1">
                                            <i class="fas fa-eye"></i>
                                       </span>`;
                        buttons += `<span class="btn btn-outline-info btn-xs rounded-circle mx-1 edit-juez" 
                                            data-toggle="modal" data-target="#add_edit_juez">
                                              <i class="fas fa-edit"></i>
                                        </span>`;
                        if (row.activo === true) {
                            buttons += `<span class="btn btn-outline-danger btn-xs rounded-circle delete-juez"
                                             data-id="${row.id}">
                                             <i class="fas fa-trash-alt"></i>
                                       </span>`;
                        }
                        // else {
                        //     buttons += `<span class="btn btn-outline-secondary btn-xs rounded-circle disabled">
                        //                      <i class="fas fa-times-circle"></i>
                        //                </span>`;
                        // }
                        return buttons;
                    }

                },
            ],
            initComplete: function (settings, json) {
                // alert('Tabla cargada');
            }
        });

        $('#data tbody').on('click', 'tr td span.details-juez', function () {
            let tr = $(this).closest('tr');
            let row = dt.row(tr);
            let idx = $.inArray(tr.attr('id'), detailRows);

            if (row.child.isShown()) {
                tr.removeClass('details bg-success');
                tr.find("td span.details-juez").removeClass('btn-outline-warning').addClass('btn-outline-success').prop('title', 'Ver detalle')
                tr.find("td span.details-juez i").removeClass('fas fa-eye-slash').addClass('fas fa-eye')
                row.child.hide();

                // Remove from the 'open' array
                detailRows.splice(idx, 1);
            } else {
                tr.addClass('details bg-success');
                tr.find("td span.details-juez").removeClass('btn-outline-success').addClass('btn-outline-warning').prop('title', 'Ocultar detalle')
                tr.find("td span.details-juez i").removeClass('fas fa-eye').addClass('fas fa-eye-slash')
                row.child(detalleJuez(row.data())).show();

                // Add to the 'open' array
                if (idx === -1) {
                    detailRows.push(tr.attr('id'));
                }
            }
        });

        $('#data tbody').on('click', 'tr td span.edit-juez', function () {
            let tr = $(this).closest('tr');
            let row = dt.row(tr);
            //let idx = $.inArray(tr.attr('id'), detailRows);
            let datos = row.data()
            $action.value = 'edit'
            $h5Title.innerText = "Editar Juez"
            // $id.value = datos.id
            $nombres.value = datos.nombres
            $apellido1.value = datos.apellido1
            $apellido2.value = datos.apellido2
            $divActivo.style.display = 'block'
            $activo.checked = datos.activo
            url = `/oficio/upd_juez2/${datos.id}/`

        });

        $('#data tbody').on('click', 'tr td span.delete-juez', function () {
            let tr = $(this).closest('tr');
            let row = dt.row(tr);
            let datos = row.data()

            url = `/oficio/del_juez2/${datos.id}/`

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
                $.ajax({
                    method: "post",
                    url: url
                }).done(function (data) {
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
                });
            }
        })

        });
    }
}


if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            jueces.initialize();
        }
    })
} else {
    jueces.initialize();
}