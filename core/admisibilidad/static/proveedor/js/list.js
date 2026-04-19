let format_Date = "dd/mm/yyyy";
let today = moment().format('DD/MM/YYYY');
let detailRows = [];
let dt;


function registrarRealizada(id) {
  console.log(id)
  Swal.fire({
    showClass: {
      popup: 'animate__animated animate__backInUp',

    },
    hideClass: {
      popup: 'animate__animated animate__backOutDown'
    },
    title: 'Confirmación',
    text: `¿Está seguro que desea cancelar el registro?`,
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
        url: window.location.pathname,
        data: {
          'action': 'upd',
          'id': id,
        },
        dataSrc: "",
        headers: {'X-CSRFToken': csrftoken}
      }).done(function (data) {
        listado.tabla(0)

      }).fail(function () {
        console.log(data)
        Swal.fire(
            'Error!',
            'La operación ha fallado. Intente nuevamente',
            'error'
        )
      });
    }
  })

}

function detalleRegistro(d) {

  let html = `
    <div class="d-flex justify-content-center align-items-center" style="background-color: #FEF9E7;">
      <div class="d-flex justify-content-start align-items-start text-success flex-column m-2" >
          <h6 class="text-secondary ml-2">Indicaciones Juez</h6>
          <div style="white-space: pre-line;" class="d-flex justify-content-start mb-3 pl-2 font-italic">
              ${d.indicaciones_juez}
          </div>
      </div>
      <div class="d-flex justify-content-center align-items-center m-2">
            <a href="javascript:registrarRealizada(${d.id})" class="btn btn-warning rounded-pill realizada"><i></i> Realizada</a>
      </div>
    </div>
  `;

  return html;
}


const listado = {
  initialize: () => {
    document.getElementById('data').className += ' table-sm'
    document.getElementById('data').style.fontSize = '12px'
    listado.tabla();
    document.onload = parpadeoText();

    $("#id_filtroEstado, #id_filtroProveedor").on("change", function () {
      listado.tabla($("#id_filtroEstado").val(), $("#id_filtroProveedor").val());
    });


  },

  tabla: (estado = 0, proveedor = 0) => {
    let visible = estado == 0 ? true : false;

    dt = $('#data').DataTable({
      responsive: true,
      autoWidth: false,
      destroy: true,
      deferRender: true,
      language: {
        "sLoadingRecords": preload,
      },
      order: [[0, "desc"]],
      ajax: {
        url: window.location.pathname,
        type: 'POST',
        data: {
          'action': 'list',
          'filtroEstado': estado,
          'filtroProveedor':proveedor,
        },
        dataSrc: "",
        headers: {
          'X-CSRFToken': csrftoken
        }
      },
      columns: [
        {"data": "id"},
        {"data": "rit"},
        {"data": "date_add"},
        {"data": "date_upd"},
        {"data": "juez.short_name"},
        {"data": "proveedor.short_name"},
        {"data": "ct"},
        {"data": "prioridad"},
        {"data": "proveido"},
        {"data": "date_upd"},
        {"data": "id"},
      ],
      columnDefs: [
        {
          targets: [-11],
          visible: false
        },
        {
          targets: [-10],
          class: 'text-left',
          render: function (data, type, row) {
            return `<strong>${data}</strong>`;

          }
        },
        {
          targets: [-8, -9],
          class: 'text-center',
          render: function (data, type, row) {
            return moment(data).format("DD/MM/YYYY hh:mm");

          }
        },
        {
          targets: [-5],
          class: 'text-center',
          visible: false,
          render: function (data, type, row) {
            return moment(data).format("DD/MM/YYYY hh:mm");

          }
        },
        {
          targets: [-2],
          class: 'text-center',
          visible: !visible,
          render: function (data, type, row) {
            return moment(data).format("DD/MM/YYYY hh:mm");

          }
        },
        {
          targets: [-1],
          class: 'text-center',
          visible: visible,
          orderable: false,
          render: function (data, type, row) {
              let buttons = `
                <div class="d-flex align-content-center justify-content-around">
                    <div>
                        <span class="btn btn-outline-success btn-xs rounded-circle details-control"><i class="fas fa-eye"></i></span>
                    </div>`;
              buttons+= `<div>
                                        <div class="custom-control custom-switch">
                                            <input type="checkbox" class="custom-control-input custo" name="chk_devolucion[]" id="customSwitch${row.rit}">
                                            <label class="custom-control-label" for="customSwitch${row.rit}"></label>
                                        </div>`;

              buttons+= `</div></div>`;
              return buttons
          }
        },
      ],
    });


    dt.on('click', ' tbody tr td span.details-control', function () {

      let tr = $(this).closest('tr');
      let row = dt.row(tr);
      let idx = $.inArray(tr.attr('id'), detailRows);

      if (row.child.isShown()) {
        tr.removeClass('details bg-success');
        tr.find("td span.details-control").removeClass('btn-outline-warning').addClass('btn-outline-success').prop('title', 'Ver detalle')
        tr.find("td span.details-control i").removeClass('fas fa-eye-slash').addClass('fas fa-eye')
        row.child.hide();

        // Remove from the 'open' array
        detailRows.splice(idx, 1);
      } else {
        row.child(detalleRegistro(row.data())).show();
        tr.addClass('details bg-success');
        tr.find("td span.details-control").removeClass('btn-outline-success').addClass('btn-outline-warning').prop('title', 'Ocultar detalle')
        tr.find("td span.details-control i").removeClass('fas fa-eye').addClass('fas fa-eye-slash')
        row.child(detalleRegistro(row.data())).show();

        // Add to the 'open' array
        if (idx === -1) {
          detailRows.push(tr.attr('id'));
        }

      }
    });


    dt.on('draw', function () {
      $.each(detailRows, function (i, id) {
        $('#' + id + ' td.details-control').trigger('click');
      });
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
