const filtro = {
    initialize: () => {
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

    },
    tabla: () => {
        $('#data').DataTable({
            responsive: true,
            autoWidth: false,
            destroy: true,
            deferRender: true,
            columnDefs: [{orderable: false, targets: 0}],
            order: [[2, 'asc']],
            ajax: {
                url: window.location.pathname,
                type: 'POST',
                data: {
                    'action': 'searchdata',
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
                {"data": "fecha_documento.human"},
                {"data": "linea_accion"},
                {"data": "user_ct.short_name"},
                {"data": "rit"},
            ],
            columnDefs: [
                {
                    targets: [-4, -3, -2],
                    class: 'text-center',
                },
                {
                    targets: [-6],
                    class: 'text-left pl-3 text-bold',
                    // render: function (data, type, row) {
                    //     return `<b class="">${row.rit}</b>`
                    //
                    // }
                },
                {
                    targets: [-1],
                    class: 'text-center',
                    orderable: false,
                    render: function (data, type, row) {
                        let buttons = '<a href="/ninez/detail/' + row.id + '/" class="btn btn-info btn-xs btn-flat"><i class="fas fa-eye"></i></a> ';

                        return buttons;
                    }
                },
            ],
            initComplete: function (settings, json) {
                // alert('Tabla cargada');
            }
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


/*
$(function(){
    let tabla = $('#data').DataTable({
        responsive: true,
        autoWidth: false,
        destroy: true,
        deferRender: true,
        columnDefs: [{ orderable: false, targets: 0 }],
        order: [[3, 'asc']],
        ajax:{
            url:window.location.pathname,
            type: 'POST',
            data: {
                'action': 'searchdata',
                'year':2022
            }, //parametros
            dataSrc: ""
        },
        columns:[
            {"data": "rit_lectura"},
            {"data": "fecha_veredicto"},
            {"data": "user_juez.short_name"},
            {"data": "lectura_programada"},
            {"data": "sala_veredicto"},
            {"data": "estado_lectura"},
            {"data": "fecha_updated"},
            {"data": "rit_lectura"},
        ],
        columnDefs:[
            {
                targets: [-8],
                class: 'text-center',
                render: function (data, type,row){
                    return `<b>${row.rit_lectura}</b>`

                }

            },
            {
                targets: [-3],
                class: 'text-center',
                render: function (data, type,row){
                    let estado = `<span class="${row.estado_lectura['color']} text-bold">${row.estado_lectura['estado']}</span>`

                    return estado

                }

            },
            {
                targets: [-1],
                class: 'text-center',
                orderable: false,
                render: function (data, type,row){
                    let buttons = '<a href="/lectura/view_lectura/'+row.id+'/" class="btn btn-info btn-xs btn-flat"><i class="fas fa-eye"></i></a> ';

                    return buttons;
                }

            },
        ],
        initComplete: function (settings, json) {
            // alert('Tabla cargada');
        }
    });
});
*/
