let visible = false;
const fecha_list = new Date();
let dt;


function detalleOficio(d) {
  let table = `
<div class="d-flex justify-content-between align-items-center mb-3">
<h4 class="text-success font-weight-light">Detalle de Información</h4>
<button type="button" class="close flex-shrink-1" data-dismiss="modal" aria-label="Close">
                        <span aria-hidden="true">&times;</span>
                    </button>
                    </div>
    <div class="d-flex justify-content-center align-items-center border-top border-bottom border-warning">
        <div class="d-flex w-50 justify-content-center align-items-center align-self-stretch ">
            <h3 class="font-weight-bold text-warning">${d.numero}</h3> 
        </div>
        <table class="table table-warning table-striped mb-0">
        <tbody>
            <tr>
                <th class="text-right">RIT:</th>
                <td class="font-weight-bold">${d.rit}</td>
            </tr>
            <tr>
                <th class="text-right">Tribunal:</th>
                <td>${d.tribunal}</td>
            </tr>
            <tr>
                <th class="text-right">Fecha de ingreso:</th>
                <td>${d.hora_ingreso}</td>
            </tr>
            <tr>
                <th class="text-right">Dirigido a:</th>
                <td>${d.institucion}</td>
            </tr>
            <tr>
                <th class="text-right">Motivo:</th>
                <td>${d.motivo}</td>
            </tr>
            <tr>
                <th class="text-right">Estado:</th>
                <td>${d.estado}</td>
            </tr>
            <tr>
                <th class="text-right">Generado por:</th>
                <td>${d.user.full_name}</td>
            </tr>`;
          if (d.tribunal.substring(0, 1) == "2") {
          table += `<tr>
                      <th class="text-right">Juez:</th>
                      <td>${d.juez}</td>
                  </tr>
                  <tr>
                      <th class="text-right">Forma de Envío:</th>
                      <td>${d.forma_envio}</td>
                  </tr>`
          }
          table += `</tbody>
         </table>
    </div>
    <div class="clearfix"></div>
    <div class="d-flex justify-content-center align-items-center mt-2">
                    <button type="button" class="btn btn-outline-success" data-dismiss="modal">Cerrar</button>
                </div>
  `;

  document.querySelector("#ModalDetalleOficio .modal-body").innerHTML = table;

}

const libro = {

  initialize: () => {
    document.getElementById('data').className += ' table-sm'
    document.getElementById('data').style.fontSize = '12px'
    libro.tabla();

    let $selectYear = document.getElementById('id_filtroYear');
    let $selectTribunal = document.getElementById('id_selectTribunal');
    $selectYear.addEventListener('change', function () {
      let selectedYearOption = this.options[$selectYear.selectedIndex];
      //console.log(selectedYearOption.value + ': ' + selectedYearOption.text);
      libro.tabla(selectedYearOption.value, $selectTribunal.options[$selectTribunal.selectedIndex].value);
    });

    $selectTribunal.addEventListener('change', function () {
      let selectedTribunalOption = this.options[$selectTribunal.selectedIndex];
      //console.log(selectedTribunalOption.value + ': ' + selectedTribunalOption.text);
      libro.tabla($selectYear.options[$selectYear.selectedIndex].value, selectedTribunalOption.value);
    });

  },

  tabla: (year = fecha_list.getFullYear(), tribunal = 1) => {
    const fecha_hoy = moment().format('LLLL');
    let tri = tribunal == '1' ? '1er. ' : '2do. ';
    visible = tribunal == '2' ? true : false;

    dt = $('#data').DataTable({
      responsive: true,
      autoWidth: false,
      destroy: true,
      deferRender: true,
      processing: false,
       language: {
            "sLoadingRecords": preload,
          },
      //order: [[0, 'desc']],
      "dom": '<"d-flex flex-wrap align-items-center justify-content-md-between justify-content-sm-center m-1"lfB>' +
          '<"clearfix">' +
          't' +
          '<"clearfix">' +
          '<"d-flex flex-wrap align-items-center justify-content-center p-1"i>' +
          '<"d-flex flex-wrap align-items-center justify-content-center p-1"p>' +
          '<"clearfix">',
      buttons: [
        {
          extend: 'excelHtml5',
          text: '<span class="far fa-file-excel text-success"></span>',
          className: 'btn btn-light',
          titleAttr: 'Exportar a Excel',
          messageTop: `Libro de oficios obtenidos al ${fecha_hoy} `,
          title: `LIBRO DE OFICIOS \n ${tri}Jdo. de Familia de San Miguel`,
          exportOptions: {
            columns: visible ? [1, 2, 3, 4, 5, 6, 7, 8] : [1, 2, 3, 4, 5, 6]
          }
        },
        {
          extend: 'pdfHtml5',
          text: '<span class="far fa-file-pdf text-danger"></span>',
          className: 'btn btn-light',
          titleAttr: 'Exportar a PDF',
          messageTop: `Libro de oficios obtenidos al ${fecha_hoy} `,
          title: `LIBRO DE OFICIOS \n ${tri}Jdo. de Familia de San Miguel`,
          orientation: 'portrait',
          pageSize: 'LETTER',
          //download    : 'open'
          exportOptions: {
            columns: visible ? [1, 2, 3, 4, 5, 6, 7, 8] : [1, 2, 3, 4, 5, 6]
          }
        },
        {
          extend: 'print',
          text: '<span class="fas fa-print text-gray-dark"></span>',
          className: 'btn btn-light',
          titleAttr: `Imprimir`,
          messageTop: `Libro de oficios obtenidos al ${fecha_hoy} `,
          title: `LIBRO DE OFICIOS \n ${tri}Jdo. de Familia de San Miguel`,
          autoPrint: true,
          exportOptions: {
            columns: ':visible'
          },
          customize: function (win) {
            $(win.document.body).css('font-size', '10pt');

            $(win.document.body).find('table').addClass('compact').css('font-size', 'inherit');
            var medias = win.document.querySelectorAll('[media="screen"]');
            for (var i = 0; i < medias.length; i++) {
              medias.item(i).media = "all";
            }
            ;
          }
        }
      ],
      ajax: {
        url: window.location.pathname,
        type: 'POST',
        data: {
          'action': 'searchdata',
          'year': year,
          'tribunal': tribunal
        }, //parametros
        dataSrc: "",
        headers: {
          'X-CSRFToken': csrftoken
        }
      },
      columns: [
        {"data": "id"},
        {"data": "numero"},
        {"data": "fecha_ingreso"},
        {"data": "rit"},
        {"data": "institucion"},
        {"data": "motivo"},
        {"data": "juez"},
        {"data": "user.short_name"},
        {"data": "estado"},
        {"data": "id"},
      ],
      columnDefs: [
        {
          targets: [-1],
          class: 'text-center',
          orderable: false,
          render: function (data, type, row) {
            let buttons = `<span class="btn btn-outline-success btn-xs rounded-circle details-control mr-1" data-toggle="modal" data-target="#ModalDetalleOficio">
                                            <i class="fas fa-eye"></i>
                                       </span>`
            if (row.estado == 'Válido') {
              buttons += `<span class="btn btn-outline-danger btn-xs rounded-circle btn-eliminar" 
                                             data-id="${row.id}" data-numero="${row.numero}">
                                             <i class="fas fa-trash-alt"></i>
                                       </span>`;
            } else {
              buttons += `<span class="btn btn-outline-secondary btn-xs rounded-circle disabled">
                                             <i class="fas fa-times-circle"></i>
                                       </span>`;
            }
            return buttons;
          }

        },
        {
          targets: [-9],
          //class: 'text-center',
          render: function (data, type, row) {
            let x = eval(row.historia)
            //console.log(x[0].fields)

            return `<b>${row.numero}</b>`

          }

        },
        {
          targets: [-2, -4,],
          visible: visible,
          searchable: false,
        },
        {
          targets: -4,
          render: function (data, type, row) {
            return row.juez !== '' ? row.juez.siglas : 'N/A';
          }

        },
        {
          targets: [-10,],
          visible: false,
          searchable: false,

        },
      ],
      initComplete: function (settings, json) {
        // alert('Tabla cargada');
      }
    });


    dt.on('click', ' tbody tr td span.details-control', function () {
      let tr = $(this).closest('tr');
      let row = dt.row(tr);
      //let idx = $.inArray(tr.attr('id'), detailRows);
      detalleOficio(row.data());

    });

    dt.on('click', 'tbody tr td span.btn-eliminar', function () {
      let id = this.getAttribute('data-id');
      let nro = this.getAttribute('data-numero');
      Swal.fire({
        showClass: {
          popup: 'animate__animated animate__backInUp',

        },
        hideClass: {
          popup: 'animate__animated animate__backOutDown'
        },
        title: 'Anulación',
        text: `¿Está seguro que desea Anular el oficio numero ${nro}?`,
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
            url: '/oficio/delete/',
            data: {
              'id': id,
            },
            dataSrc: "",
            headers: {'X-CSRFToken': csrftoken}
          }).done(function (data) {
            if (Object.keys(data).length == 0) {
              libro.tabla(year, tribunal)
              Swal.fire({
                title: 'Anulado!',
                text: 'El número de oficio ha sido anulado con éxito.',
                icon: 'success',
                allowOutsideClick: false,
                allowEscapeKey: false
              });
            } else {
              Swal.fire({
                title: 'Error!',
                text: 'No tiene permisos suficientes para completar la solicitud.',
                icon: 'error',
                allowOutsideClick: false,
                allowEscapeKey: false
              });
            }
          }).fail(function () {
            console.log(data)
            Swal.fire(
                'Error!',
                'La anulación del registro ha fallado. Intente nuevamente',
                'error'
            )
          });
        }
      })

    });

    // On each draw, loop over the `detailRows` array and show any child rows
    // dt.on('draw', function () {
    //     $.each(detailRows, function (i, id) {
    //         console.log(i)
    //         console.log(id)
    //         $('#' + id + ' td.details-control').trigger('click');
    //     });
    // });


  }
}


if (document.readyState === 'loading') {

  document.addEventListener('readystatechange', (event) => {
    if (event.target.readyState === 'interactive') {
      libro.initialize();
    }
  });
} else {
  libro.initialize();
}
