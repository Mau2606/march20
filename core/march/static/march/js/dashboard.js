const divZoomId = document.getElementById('target-zoom');

function cardZoom(sala) {
  return `<div class="card m-1 p-1" style="width: 12.5rem;">
                <div class="card-body shadow rounded d-flex flex-column align-items-center justify-content-center">
                    <h4 class="mb-2 text-bold text-info">${sala.nombre}</h4>
                    <p class="mb-2 text-bold">
                        ${sala.id}
                        <i class="far fa-copy copiar fa-xs ml-1 text-primary"
                           data-clipboard-text="${sala.id}"
                           title="Click para copiar"></i>
                    </p>

                        <small class="mb-2 copiar text-primary d-none d-md-block"
                            data-clipboard-text="${sala.user}" 
                               
                               title="Click para copiar">${sala.user === undefined ? '' : sala.user}</small>

                        <small class="mb-2 text-bold text-info copiar d-none d-md-block"
                               data-clipboard-text="${sala.pass}"
                               title="Click para copiar">${sala.pass === undefined ? '' : sala.pass}</small>
                </div>
            </div>`;
}


function birthDay() {
  const meses = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto',
  'septiembre', 'octubre', 'noviembre', 'diciembre']
  const fecha_cumple_hoy = new Date();
  const mes_actual = fecha_cumple_hoy.getMonth();
  const tab = document.querySelector(`#${meses[mes_actual]}-tab`)
  const content_tab = document.querySelector(`#${meses[mes_actual]}`)

  tab.classList.add('active');
  tab.setAttribute('aria-selected',true)
  content_tab.classList.add('show','active');
}


const lecturaSemanal = {
  initialize: () => {

    const z = zoom.map(ele => cardZoom(ele))
    z.map(ele => {
      divZoomId.innerHTML += ele
    });

    lecturaSemanal.datosAjax();

    const $previo = document.getElementById('previo');
    $previo.addEventListener('click', (e) => {
      e.preventDefault();
      let fecha = $previo.getAttribute('data-fechaPrevio').toString()
      lecturaSemanal.datosAjax(fecha);
    });

    const $sgte = document.getElementById('sgte');
    $sgte.addEventListener('click', (e) => {
      e.preventDefault();
      let fecha = $sgte.getAttribute('data-fechaSgte').toString()
      lecturaSemanal.datosAjax(fecha);
    });

    birthDay();

  },
  loadLecturas: (datos) => {
    const $divLecturaFallo = document.getElementById("divLecturaFallo");
    $divLecturaFallo.innerHTML = ''

    const fechas_semanas = (lunes) => {
      const $aFollowing = document.getElementById('sgte');
      const $aPrevios = document.getElementById('previo');

      let fechaObj = moment(lunes, 'DD/MM/YYYY')
      let lun = fechaObj.format('YYYY-MM-DD')
      let lun7 = moment(lun).add(7, 'days').format('YYYY-MM-DD')
      let lun_7 = moment(lun).subtract(7, 'days').format('YYYY-MM-DD')

      $aFollowing.setAttribute('data-fechaSgte', lun7)
      $aPrevios.setAttribute('data-fechaPrevio', lun_7)

    }

    const dia = (dia) => {
      let $div = document.createElement('div');
      $div.setAttribute('class', 'p-2 bd-highlight border-top text-center');
      $div.setAttribute('style', 'width: 20%');

      let $h4 = document.createElement('h4');
      $h4.setAttribute('class', 'display-5')
      $h4.textContent = dia.dia;

      let $h6 = document.createElement('h6');
      $h6.setAttribute('class', 'text-bold')
      $h6.textContent = dia.fecha;
      if (dia.dia == 'Lunes') {
        fechas_semanas(dia.fecha)
      }

      $div.appendChild($h4)
      $div.appendChild($h6)

      $div.appendChild(li_lectura(dia.datos))
      //li_lectura(dia.datos)
      return $div
    }

    const li_lectura = (lect) => {
      const $div_ul = document.createElement('div');
      $div_ul.setAttribute('class', 'p-2  bd-highlight d-flex align-items-center justify-content-center')
      const $div_group = document.createElement('div');
      $div_group.setAttribute('class', 'list-group w-100');

      if (lect.length > 0) {
        lect.forEach(dat => {
          let $li_a = document.createElement('a');
          $li_a.setAttribute('class', 'list-group-item list-group-item-action text-left');
          $li_a.setAttribute('href', `http:\\\\${window.location.host}\\sala\\view_lectura\\${dat.id}\\`);

          let divClass = 'd-flex flex-wrap w-100 justify-content-between';
          let $div_1 = document.createElement('div');
          $div_1.setAttribute('class', divClass);

          let $div_2 = document.createElement('div');
          $div_2.setAttribute('class', divClass);

          let $div_3 = document.createElement('div');
          $div_3.setAttribute('class', divClass);

          let $p_rit = document.createElement('p');
          $p_rit.setAttribute('class', 'mb-1 text-bold');

          let $h5_hora = document.createElement('h5');
          $h5_hora.setAttribute('class', 'mb-1');

          let $small_sala = document.createElement('small');
          $small_sala.setAttribute('class', 'mb-1');

          let $small_juez = document.createElement('small');

          let $small_estado = document.createElement('small');
          $small_estado.setAttribute('class', `mb-1 text-bold ${dat.estado.color}`);

          $p_rit.textContent = dat.rit;
          $h5_hora.textContent = dat.hora;
          $small_sala.textContent = `Sala ${dat.sala}`;
          $small_juez.textContent = dat.juez;
          $small_estado.textContent = dat.estado.estado;

          $div_1.appendChild($p_rit);
          $div_2.appendChild($h5_hora);
          $div_2.appendChild($small_sala);
          $div_3.appendChild($small_juez);
          $div_3.appendChild($small_estado);
          $li_a.appendChild($div_1);
          $li_a.appendChild($div_2);
          $li_a.appendChild($div_3);
          $div_group.appendChild($li_a);
          $div_ul.appendChild($div_group);
        });

      } else {
        let $h4_0 = document.createElement('h4');
        $div_ul.setAttribute('class', 'p-2 bd-highlight d-flex align-items-center justify-content-center h-75')
        $h4_0.setAttribute('class', 'text-bold text-secondary')
        $h4_0.textContent = "No hay";
        $div_ul.appendChild($h4_0);
      }

      return $div_ul

    }

    datos.forEach(ele => {
      $divLecturaFallo.appendChild(dia(ele))
    })


  },

  datosAjax: (fecha = moment().format('YYYY-MM-DD')) => {

    parameters = {
      'fecha': fecha
    }
    $.ajax({
      url: window.location.pathname,
      type: 'POST',
      data: parameters,
      dataType: 'json',
    }).done(function (data) {
      lecturaSemanal.loadLecturas(data)

      if (!data.hasOwnProperty('error')) {
        //callback();
        return false;
      }

    }).fail(function (jqXHR, textStatus, errorThrown) {
      alert(textStatus + ': ' + errorThrown);
    }).always(function (data) {

    });

  },

}


if (document.readyState === 'loading') {

  document.addEventListener('readystatechange', (event) => {
    if (event.target.readyState === 'interactive') {
      lecturaSemanal.initialize();
    }
  });
} else {
  lecturaSemanal.initialize();

}