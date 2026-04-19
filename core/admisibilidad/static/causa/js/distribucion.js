const listado_pro = {
  initialize: () => {
    document.getElementById('tb_proveedor').className += ' table-sm';
    document.getElementById('tb_proveedor').style.fontSize = '12px';
    listado_pro.tabla();
    document.onload = parpadeoText();


  },

  tabla: () => {
    let dt = new DataTable('#tb_proveedor', {
      responsive: true,
      autoWidth: false,
      destroy: true,
      deferRender: true,
      info: false,
      ordering: false,
      searching: false,
      paging: false,
      language: {
        "sLoadingRecords": preload,
      },
      order: [[0, "asc"]],
      ajax: {
        url: window.location.pathname,
        type: 'POST',
        data: {
          'action': 'list_proveedor',
        },
        dataSrc: "",
        headers: {
          'X-CSRFToken': csrftoken
        }
      },
      columns: [
        {"data": "nro_rit"},
        {"data": "proveedor"},
      ],
      columnDefs: [
        {
          targets: [-2],
          class: 'text-center align-middle text-bold',
          orderable: false,
        },
        {
          targets: [-1],
          class: 'text-center',
          orderable: false,
          render: function (data, type, row) {
            let html = `
                                    <div class="d-flex justify-content-around align-items-center" xmlns="http://www.w3.org/1999/html">
                                        <input type="hidden" name="id_pro[]" value="${row.id}" />
                                        <select class="form-control form-control-sm" name="sel_proveedor[]" required>`

            proveedores.map(ele => {
              html += `<option value=${ele.value} ${ele.value == row.proveedor ? 'selected' : ''}>${ele.nombre}</option>`
            });

            html += `</select></div>`;
            return html;
          }

        },

      ],
      // initComplete: function (settings, json) {
      //
      // }
    });
  }
}


if (document.readyState === 'loading') {

  document.addEventListener('readystatechange', (event) => {
    if (event.target.readyState === 'interactive') {
      listado_pro.initialize();
    }
  });
} else {
  listado_pro.initialize();
}