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

    $selectMateria.addEventListener('change', (e) => {
      listado.tabla(e.target.value)
    })

  },

  tabla: (materia = '') => {

    let dt = $('#data').dataTable({
      responsive: true,
      autoWidth: false,
      destroy: true,
      deferRender: true,
      order: [[0, "desc"]],
      ajax: {
        url: window.location.pathname,
        type: 'POST',
        data: {
          'action': 'list',
          'materia': materia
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
        {"data": "estado_adm.nombre"},
        {"data": "date_upd"},
        {"data": "estado_user.short_name"},
        {"data": "id"},
      ],
      columnDefs: [
        {
          targets: [-1],
          class: 'text-center',
          orderable: false,
          render: function (data, type, row) {
            let buttons = `
                                    <div class="d-flex justify-content-around align-items-center">
                                    <button type="button" class="btn btn-outline-success btn-xs rounded history" data-id="${row.id}" data-toggle="modal" data-target="#modalForm"><i class="far fa-file-alt"></i></button>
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
        let historia =[];
        let aux = ''
        document.getElementById('rit-title').innerHTML = `<i
                                class="fas fa-barcode m-2"></i> ${data[0].rit}`;
        data.forEach((ele) => {
          //aux = lineaTiempo(ele);
          historia.push(lineaTiempo(ele));
          //aux = ''
        })

        historia.slice().reverse().forEach((e)=>{
          $historia.querySelector('.timeline').innerHTML += e
        })


      });

    });
  }

}

function lineaTiempo(dato) {

  if (dato.estado_adm.id == 1) {
    return `
                <li class="event" data-date="${dato.date_add}">
                <h5 class="text-bold text-success"><i class="fas fa-sign-in-alt"></i> ${dato.estado_adm.nombre}</h5>
                <div class="d-flex justify-content-around flex-column">
                    <span class="font-weight-light">
                        <span class="text-muted"><i class="fa fa-filter"></i> Forma de Ingreso:</span> 
                        <span class="text-secondary text-bold">${dato.forma_ingreso.nombre == 'OJV'? 'Oficina Judicial Virtual': dato.forma_ingreso.nombre}</span>
                    </span>
                    <span class="font-weight-light">
                        <span class="text-muted"><i class="fas fa-file-signature"></i> Pauta PUIG:</span> 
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
