let format_Date = "dd/mm/yyyy";
let today = moment().format('DD/MM/YYYY');
let btn_filtro = document.getElementById('btn-filtro')
let action = document.getElementById('action_list')



function ritDigito(rit) {
  let nro = rit.split('-')[1]
  let len = nro.length
  return parseInt(nro.substring(len - 1))
}


function selectProveedor(rit, id_pro) {
  try {
    let obtenerDigito = ritDigito(rit);
    const primerResultado = ritProveedores.find(rpro => rpro.nro_rit === obtenerDigito);
    return primerResultado['proveedor_id'] == id_pro ? 'selected' : '';
  } catch (e) {
    return '';
  }

}


const listado = {
  initialize: () => {
    document.getElementById('data').className += ' table-sm';
    document.getElementById('data').style.fontSize = '12px';
    listado.tabla();
    document.onload = parpadeoText();

    $("#selTodosRit").change(function () {
      $("input:checkbox").prop('checked', $(this).prop("checked"));
    });

    btn_filtro.addEventListener('click', (e) => {
      e.preventDefault();
      estado_adm = document.getElementById('id_filtroEstadoAdm').value
      action.value = estado_adm == 6 ? 'reasignacion':'distribucion'
      proveedor = document.getElementById('id_filtroProveedor').value
      listado.tabla(estado_adm, proveedor)
    })

  },

  tabla: (estado_adm=5, proveedor = 0) => {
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
          'estado_adm': estado_adm,
          'proveedor':proveedor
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
        // {
        //   targets: [-2],
        //   class: 'text-justify',
        //   orderable: false,
        //   render: function (data, type, row) {
        //     return row.notas_publico;
        //   }
        //
        // },
        {
          targets: [-1],
          class: 'text-center',
          orderable: false,
          render: function (data, type, row) {
            let html = `
                                    <div class="d-flex justify-content-around align-items-center" xmlns="http://www.w3.org/1999/html">
                                        <select class="form-control form-control-sm" required name="sel_distribucion[]">`


              proveedores.map(ele => {
                html += `<option value=${ele.value} ${row.estado_adm.id == 5?selectProveedor(row.rit, ele.value):(ele.value==row.proveedor.id?'selected':'')}>${ele.nombre}</option>`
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

    // $('#data tbody').on('click', 'tr td span.upd-causa', function () {
    //   let tr = $(this).closest('tr');
    //   let row = dt.row(tr);
    //   let datos = row.data();
    //   agregarInstrucciones(datos);
    // });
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
