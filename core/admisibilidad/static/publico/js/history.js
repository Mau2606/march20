let $selectYear = document.querySelector("select[name='filtroYear']");
let $selectMateria = document.querySelector("select[name='filtroMateria']");
let $historia = document.querySelector(".modal .modal-dialog .modal-body");
let $modalForm = document.getElementById('modalForm');

function historial(datos) {
  alert("hola");

}

const listado = {
  initialize: () => {
    document.getElementById('data').className += ' table-sm';
    document.getElementById('data').style.fontSize = '12px';
    $modalForm.querySelector(".modal-dialog").className += ' modal-lg';
    listado.tabla();
    document.onload = parpadeoText();

    $selectMateria.addEventListener('change', (e) => {
      listado.tabla(e.target.value, $selectYear.value)
    })
    $selectYear.addEventListener('change', (e) => {
      listado.tabla($selectMateria.value, e.target.value)
    })


  },

  tabla: (materia = '', year = 2024) => {

    let dt = $('#data').dataTable({
      responsive: true,
      autoWidth: false,
      destroy: true,
      deferRender: true,
      language: {
        "sLoadingRecords": preload,
      },
      order: materia != '' ? [[0, "desc"]] : [[2, "desc"]],
      ajax: {
        url: window.location.pathname,
        type: 'POST',
        data: {
          'action': 'list',
          'materia': materia,
          'year': year,
        },
        dataSrc: "",
        headers: {
          'X-CSRFToken': csrftoken
        }
      },
      columns: [
        {"data": "id_list"},
        {"data": "rit"},
        {"data": "date_add"},
        {"data": "forma_ingreso.nombre"},
        {"data": "estado_adm.nombre"},
        {"data": "date_upd"},
        {"data": "estado_user.short_name"},
        {"data": "id"},
      ],
      columnDefs: [
        {
          targets: [-8],
          visible: false,
        },
        {
          targets: [-7],
          render: function (data, type, row) {
            return `<strong>${row.rit}</strong>`
          }
        },
        {
          targets: [-6],
          render: function (data, type, row) {
            return `${row.date_add}`
          }
        },
        {
          targets: [-5],
          render: function (data, type, row) {

            return `${row.forma_ingreso.nombre == '' ? 'S/I' : row.forma_ingreso.nombre}`
          }
        },
        {
          targets: [-4],
          render: function (data, type, row) {
            let estado = row.estado_adm.nombre == '' ? 'S/I' : row.estado_adm.nombre;
            return `<strong>${estado}</strong>`
          }
        },
        {
          targets: [-3],
          render: function (data, type, row) {
            return `${row.date_upd}`
          }
        },
        {
          targets: [-2],
          render: function (data, type, row) {

            return `${row.estado_user.short_name}`
          }
        },
        {
          targets: [-1],
          class: 'text-center',
          orderable: false,
          render: function (data, type, row) {
            let buttons = `
                                    <div class="d-flex justify-content-around align-items-center">
                                    <button type="button" class="btn btn-outline-${row.date_add != 'S/I' ? 'success' : 'secondary'} 
                                    btn-xs rounded history ${row.date_add != 'S/I' ? '' : 'disabled'}" 
                                           data-id="${row.id}" data-toggle="modal" ${row.date_add != 'S/I' ? '' : 'disabled'} data-target="#modalForm">
                                           <i class="far fa-file-alt"></i>
                                    </button>
                                    </div>
                                    `;
            return buttons;
          }

        },

      ],
      initComplete: function (settings, json) {
        // alert('Tabla cargada');
        //console.log(datos.rows().count())
      }
    });


    $('#data').on('click', 'tbody tr td div button', function () {
      let id = this.getAttribute('data-id');
      $.ajax({
        method: "POST",
        url: window.location.pathname,
        data: {
          'action': 'history',
          'id': id,
        },
        dataSrc: "",
        headers: {'X-CSRFToken': csrftoken}
      }).done(function (data) {
        $historia.querySelector('.timeline').innerHTML = '';
        let historia = [];
        let aux = ''
        document.getElementById('rit-title').innerHTML = `<i
                                class="fas fa-barcode m-2"></i> ${data[0].rit}`;
        console.log(data);
        data.forEach((ele) => {
          //aux = lineaTiempo(ele);
          historia.push(lineaTiempo(ele));
          //aux = ''
        })

        historia.slice().reverse().forEach((e) => {
          $historia.querySelector('.timeline').innerHTML += e
        })


      });

    });
  }

}

function lineaTiempo(dato) {
  console.log(dato)
  if (dato.estado_adm.id == 1) {
    return `
                <li class="event" data-date="${dato.date_add}">
                <h5 class="text-bold text-success"><i class="fas fa-sign-in-alt"></i> ${dato.estado_adm.nombre}</h5>
                <div class="d-flex justify-content-around flex-column">
                    <span class="font-weight-light">
                        <span class="text-muted"><i class="fa fa-filter"></i> Forma de Ingreso:</span> 
                        <span class="text-secondary text-bold">${dato.forma_ingreso.nombre == 'OJV' ? 'Oficina Judicial Virtual' : dato.forma_ingreso.nombre}</span>
                    </span>
                    <span class="font-weight-light">
                        <span class="text-muted"><i class="fas fa-signal"></i> Pauta PUIG:</span> 
                        <span class="text-secondary text-bold">${dato.evaluacion_puig.nombre}</span>
                    </span>
                    <span class="w-100 font-weight-light">
                        <span class="text-muted"><i class="fas fa-eye"></i> Observaciones:</span>
                        <span class="text-secondary text-bold">${dato.notas_publico != '' ? dato.notas_publico : 'sin Observaciones'}</span>
                    </span>
                </div>
                <div class="text-bold text-secondary"><i class="fa fa-user"></i> ${dato.estado_user.short_name} - U. ${dato.estado_user.unidad}</div>
                
            </li>`
  }

  if (dato.estado_adm.id == 2) {
    return `
                <li class="event" data-date="${dato.date_upd}">
                <h5 class="text-bold text-success"><i class="fas fa-reply"></i> ${dato.estado_adm.nombre}</h5>
                <div class="text-bold text-secondary"><i class="fa fa-user"></i> ${dato.estado_user.short_name} - U.${dato.estado_user.unidad}</div>
            </li>`
  }

  if (dato.estado_adm.id == 3) {
    return `
                <li class="event" data-date="${dato.date_upd}">
                <h5 class="text-bold text-success"><i class="fas fa-reply"></i> ${dato.estado_adm.nombre}</h5>
                <div class="text-bold text-secondary"><i class="fa fa-user"></i> ${dato.estado_user.short_name} - U. ${dato.estado_user.unidad}</div>
            </li>`
  }

  if (dato.estado_adm.id == 5) {
    return `
                <li class="event" data-date="${dato.date_upd}">
                <h5 class="text-bold text-success"><i class="fas fa-reply"></i> ${dato.estado_adm.nombre}</h5>
                <div class="text-bold text-secondary"><i class="fa fa-user"></i> ${dato.estado_user.short_name} - U. ${dato.estado_user.unidad}</div>
                <div class="text-justify font-weight-light">
                    <i class="fas fa-file-signature text-secondary"></i> <span class="text-info border-bottom font-weight-bold">Indicaciones</span><br>   
                    <span style="white-space: pre-line;">${dato.indicaciones_juez}</span>
                </div>
            </li>`
  }

  if (dato.estado_adm.id == 6) {
    return `
                <li class="event" data-date="${dato.date_upd}">
                <h5 class="text-bold text-success"><i class="fas fa-reply"></i> ${dato.estado_adm.nombre}</h5>
                <div class="text-bold text-secondary"><i class="fa fa-user"></i> ${dato.estado_user.short_name} - U. ${dato.estado_user.unidad}</div>
                <div class="text-bold text-info"><i class="bi bi-person-workspace"></i> ${dato.proveedor.short_name} - U. ${dato.proveedor.unidad}</div>
                <div class="text-bold text-warning"><i class="bi bi-toggle2-off"></i> ${dato.proveido}</div>
            </li>`
  }

  return false

}


if (document.readyState === 'loading'
) {

  document.addEventListener('readystatechange', (event) => {
    if (event.target.readyState === 'interactive') {
      listado.initialize();
    }
  });
} else {
  listado.initialize();
}
