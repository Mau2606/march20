let format_Date = "dd/mm/yyyy";
let today = moment().format('DD/MM/YYYY');
let url = '/adm/juez/list';
console.log(window.location.pathname);

function agregarInstrucciones(datos) {

  document.getElementById("lblRIT").innerText = datos.rit;
  document.getElementById("lblFormaIngreso").innerText = datos.forma_ingreso.nombre;
  document.getElementById("lblObservaciones").innerText = datos.notas_publico;
  url = `/adm/juez/update/${datos.id}/`;

}

const listado = {
  initialize: () => {
    document.getElementById('data').className += ' table-sm';
    document.getElementById('data').style.fontSize = '12px';
    listado.tabla();
    document.onload = parpadeoText();

    document.querySelectorAll('body form input')[0].setAttribute('value', 'derivacion');

    $("#selTodosRit").change(function () {
      $("input:checkbox").prop('checked', $(this).prop("checked"));
    });

  },

  tabla: () => {
    let dt = $('#data').DataTable({
      responsive: true,
      autoWidth: false,
      destroy: true,
      deferRender: true,
      language: {
        "sLoadingRecords": preload,
      },
      //order: [[5, "asc"], [3, "desc"]],
      ajax: {
        url: window.location.pathname,
        type: 'POST',
        data: {
          'action': 'list',
        },
        dataSrc: "",
        headers: {
          'X-CSRFToken': csrftoken
        }
      },
      columns: [
        {"data": "rit"},
        {"data": "date_add"},
        {"data": "forma_ingreso.nombre"},
        {"data": "notas_publico"},
        {"data": "id"},
      ],
      columnDefs: [
        {
          targets: [-2],
          class: 'text-justify',
          orderable: false,
          render: function (data, type, row) {
            return row.notas_publico;
          }

        },
        {
          targets: [-1],
          class: 'text-center',
          orderable: false,
          render: function (data, type, row) {
            let buttons = `
                <span class="btn btn-outline-success btn-xs rounded-circle upd-causa" data-toggle="modal" data-target="#modalForm"><i class="fas fa-edit"></i></span>`;
            return buttons;
          }

        },

      ],
      initComplete: function (settings, json) {
        // alert('Tabla cargada');
        //console.log(datos.rows().count())
      }
    });

    $('#data tbody').on('click', 'tr td span.upd-causa', function () {
      let tr = $(this).closest('tr');
      let row = dt.row(tr);
      let datos = row.data();
      agregarInstrucciones(datos);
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
