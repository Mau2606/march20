const usuarios = {
  initialize: () => {
    document.getElementById('data').className += ' table-sm'
    usuarios.tabla();
    let $select = document.getElementById('id_filtroEstado');
    $select.addEventListener('change', function () {
      let selectedOption = this.options[$select.selectedIndex].value;
      usuarios.tabla(selectedOption);
    });
  },
  tabla: (estado = 1) => {
    $('#data').DataTable({
      responsive: true,
      autoWidth: false,
      destroy: true,
      deferRender: true,
      stateSave: true,
      order: [[6, "asc"], [4, "asc"], [5, "asc"], [2, "asc"]],
      language: {
        "sLoadingRecords": preload,
      },
      ajax: {
        url: window.location.pathname,
        type: 'POST',
        data: {
          'action': 'searchdata',
          'estado': estado
        }, //parametros
        dataSrc: "",
        headers: {
          'X-CSRFToken': csrftoken
        }
      },
      columns: [
        {"data": "username"},
        {"data": "full_name"},
        {"data": "image"},
        {"data": "groups"},
        {"data": "unidad"},
        {"data": "cargo"},
        {"data": "estado"},
        {"data": "id"},
      ],
      columnDefs: [
        {
          targets: [-6],
          class: 'text-center',
          ordenable: false,
          render: function (data, type, row) {
            return '<img src="' + row.image + '" class="img-fluid mx-auto d-block" style="width: 20px; height: 20px;">';
          }
        },
        {
          targets: [-5],
          class: 'text-center',
          ordenable: false,
          render: function (data, type, row) {
            var html = '';
            $.each(row.groups, function (key, value) {
              html += '<span class="badge badge-success">' + value.name + '</span> ';
            })
            return html;
          }
        },
        {
          targets: [-4],
          class: 'text-center',
          render: function (data, type, row) {
            return '<span style="font-size: 14px;">' + row.unidad + '</span>';
          }
        },
        {
          targets: [-3],
          class: 'text-center',
          render: function (data, type, row) {
            return '<span style="font-size: 14px;">' + row.cargo + '</span>';
          }
        },
        {
          targets: [-2],
          class: 'text-center',
          render: function (data, type, row) {
            var html = '<span class="d-none">' + row.estado.estado + '</span>';
            html += '<div class="mx-auto d-block rounded-circle ' + row.estado.color + '" style="width: 15px; height: 15px;"></div>';
            return html;
            //return row.estado.estado;
          }
        },
        {
          targets: [-1],
          class: 'text-center',
          orderable: false,
          render: function (data, type, row) {
            var buttons = '<a href="/user/update/' + row.id + '" class="btn btn-warning rounded btn-xs btn-flat"><i class="fas fa-edit"></i></a> ';
            buttons += '<a href="/user/delete/' + row.id + '" class="btn btn-danger rounded btn-xs btn-flat"><i class="fas fa-trash-alt"></i></a>'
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
      usuarios.initialize();
    }
  });
}