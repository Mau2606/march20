let format_Date = "dd/mm/yyyy";
moment.locale('es');
let dt;

const tablaCertificado = {
    initialize: () => {
        tablaCertificado.tabla()


    },


    tabla: () => {
        dt = $('#data').DataTable({
            responsive: true,
            autoWidth: false,
            destroy: true,
            deferRender: true,
            processing: true,
            //serverSide: true,
            order: [[0, 'desc']],
            ajax: {
                url: window.location.pathname,
                type: 'POST',
                data: {
                    'action': 'datalist'
                }, //parametros
                dataSrc: "",
                headers: {
                    'X-CSRFToken': csrftoken
                },

            },
            columns: [
                {"data": "fecha_add"},
                {"data": "rit_certificado"},
                {"data": "nombres_certificado"},
                {"data": "funcionario.short_name"},
                {"data": "id"},
            ],
            columnDefs: [
                {
                    targets: [4],
                    class: 'text-center',
                    orderable: false,
                    render: function (data, type, row){
                        let pdf = `<a href="/sala/certificado/pdf/${row.id}/" target="_blank"
                                     class="btn text-danger" rel="tooltip"
                                     data-toggle="tooltip" title="Crear a PDF"><i class="far fa-file-pdf"></i></a>`
                        return pdf
                    }
                },
                {
                    targets: [0],
                    class: 'text-center',
                    render: function (data, type, row) {
                        return moment(data).format("DD/MM/YYYY HH:mm");
                    }

                },
                {
                    targets: [1],
                    class: 'text-center',
                    render: function (data, type, row) {
                        return `<b>${row.rit_certificado}</b>`

                    }

                },
            ],

            initComplete: function (settings, json) {

            }
        });
    }

}


if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            tablaCertificado.initialize();
        }
    });
} else {
    tablaCertificado.initialize();
}