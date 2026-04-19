let option_money = {style: 'currency', currency: 'CLP'}
const today = new Date();

const table_IMRM = {
    initialize: () => {

        
        const mes = today.getMonth() + 1; //January is 0!

        const columUtm = document.querySelectorAll(".utm_column");
        console.log(columUtm);
        /*.forEach((colum)=>{
            console.log(colum);
            //colum.style.display = 'none';
        });*/

        table_IMRM.selIMRM();
        table_IMRM.selYearUTM(mes)
        table_IMRM.cargarTable()

        document.getElementById('id_selectIMRM').addEventListener('change', () => {
            table_IMRM.selIMRM(1)
        });

        document.getElementById('id_yearUTM').addEventListener('change', () => {
            table_IMRM.selYearUTM();
        });

        document.getElementById('id_monthUTM').addEventListener('change', () => {
            table_IMRM.selMonthUTM();
        });
    },

    /* funciones que rellenan los select y permite actualizar la tabla según selección */
    selIMRM: (f = 0) => {
        const $selIMRMElem = document.getElementById('id_selectIMRM');
        const $valorIMRM = document.getElementById('valor_imrm');

        if (f == 0) {
            for (let i = 0; i < imrm_dict.length; i++) {
                let option = document.createElement('option');
                option.value = imrm_dict[i]['imrm'];
                option.text = imrm_dict[i]['periodo'];

                if (today >= new Date(imrm_dict[i]['desde']) && today <= new Date(imrm_dict[i]['hasta'])) {
                    option.selected = true
                    $valorIMRM.innerHTML = table_IMRM.formatoIMRM(imrm_dict[i]['imrm'])
                }
                $selIMRMElem.appendChild(option);
            }
        } else {
            $valorIMRM.innerHTML = table_IMRM.formatoIMRM($selIMRMElem.value)
            table_IMRM.cargarTable()
        }
    },

    selYearUTM: (month = 0) => {
        const $yearElem = document.getElementById('id_yearUTM');
        const $mesElem = document.getElementById('id_monthUTM');
        const $utmElem = document.getElementById('valor_utm');
        const $hdnUTMElem = document.getElementById('hdnUTM');

        for (let i = $mesElem.options.length; i >= 0; i--) {
            $mesElem.remove(i);
        }

        const agregar = (year) => {
            const $mesElem = document.getElementById('id_monthUTM');

            const valores = utms_dict.filter(function (element) {
                return element.year == year;
            });

            let option = document.createElement('option');
            option.value = '';
            option.text = 'Elija mes';
            $mesElem.appendChild(option);

            for (let i = 0; i < valores.length; i++) {
                option = document.createElement('option');
                option.value = valores[i]['month'];
                option.text = valores[i]['month_str'];
                $mesElem.appendChild(option);
            }
        };

        agregar($yearElem.value);


        if (month != 0) {
            document.querySelector('#id_monthUTM [value="' + month + '"]').selected = true;
            const utm_valores = utms_dict.filter(function (element) {
                return element.year === parseInt($yearElem.value) && element.month === parseInt($mesElem.value);
            });
            $utmElem.innerHTML = table_IMRM.formatoIMRM(utm_valores[0].utm)
            $hdnUTMElem.value = utm_valores[0].utm
        } else {
            $utmElem.innerHTML = "Elija mes"
        }
    },

    selMonthUTM: () => {
        const $yearElem = document.getElementById('id_yearUTM');
        const $mesElem = document.getElementById('id_monthUTM');
        const $utmElem = document.getElementById('valor_utm');
        const $hdnUTMElem = document.querySelector('#hdnUTM');

        const utm_valores = utms_dict.filter(function (element) {
            return element.year === parseInt($yearElem.value) && element.month === parseInt($mesElem.value);
        });

        if (utm_valores.length > 0 && Array.isArray(utm_valores)) {
            $utmElem.innerHTML = table_IMRM.formatoIMRM(utm_valores[0].utm);
            $hdnUTMElem.value = utm_valores[0].utm
            table_IMRM.cargarTable()
        } else {
            $utmElem.innerHTML = 'Elija mes';
        }
    },

    /* funciones que manejan la presentación de la tabla*/
    cargarTable: () => {
        const $selIMRMElem = document.getElementById('id_selectIMRM');
        const $tableIMRM = document.getElementById('tbody_imrm')
        const $hdnUTMElem = document.getElementById('hdnUTM');

        table_IMRM.spinner_tabla()

        setTimeout(function () {
            $tableIMRM.innerHTML = ''
            $tableIMRM.innerHTML = table_IMRM.drawtable($selIMRMElem.value, $hdnUTMElem.value)
        }, 500);

    },

    drawtable: (imrm, utm) => {
        let tabla = '';
        for (let i = 1; i < 11; i++) {
            tabla += `<tr class="${i % 2 == 0 ? 'table-primary' : ''}">`
            for (let j = 0; j < 100; j = j + 10) {
                let cal_imrm = table_IMRM.calculoIMRM(i + j, imrm)
                let cal_imrm_str = cal_imrm.toLocaleString('es-CL')
                let cal_utms = table_IMRM.calculoUtms(cal_imrm, utm)
                tabla += `
                <td class="text-center ${table_IMRM.tablaDescatado(i + j)}">${i + j} </td>
                <td class="text-center ${table_IMRM.tablaDescatado(i + j)}">${cal_imrm_str}</td>
                <td class="text-center  ${table_IMRM.tablaDescatado(i + j)}" style="display:none;">${cal_utms}</td>`;
            }
            tabla += '</tr>';
        }
        return tabla;
    },

    spinner_tabla: () => {
        const $tableIMRM = document.getElementById('tbody_imrm')
        $tableIMRM.innerHTML = ""
        let $tr = document.createElement('tr');
        $tr.innerHTML = '<tr>\n' +
            '<td colspan="30">\n' +
            '   <div id="load_table" class="d-flex justify-content-center align-items-center  bg-secondary" style="min-height: 300px;">\n' +
            '       <div class="spinner-grow text-info m-10 opacity-0" role="status"></div>\n' +
            '       <span class="text-info"> Cargando...</span>\n' +
            '   </div>\n' +
            '</td>'
        $tableIMRM.appendChild($tr);
    },

// revisar de aquí hacia abajo


    /* función que da formato tipo moneda local al ingreso minimo */
    formatoIMRM: (imrm) => {
        let imrm_int = parseInt(imrm)
        return imrm_int.toLocaleString('es-CL', option_money)
    },
    /* funcion que permite destacar algunos porcentajes de la tabla con
    distinto color */
    tablaDescatado: (porciento) => {
        let class_css = '';
        switch (porciento) {
            case 30:
                class_css = 'bg-warning text-dark fw-bold';
                break;
            case 40:
                class_css = 'bg-primary text-light fw-bold';
                break;
            case 60:
                class_css = 'bg-success text-light fw-bold';
                break;
            default:
                class_css = '';
                break;

        }
        return class_css;
    },

    /* Manejo de controles UTMs */


    /* funcion que realiza el calculo del valor de UTM, según el dinero dado y devuelve en diferentes formatos */
    calculoUtms: (dinero, utm_mes, decimales = 3, tipo = 1) => {
        let utms = '';
        let valor_humano = dinero / utm_mes;
        if (tipo == 1) {
            utms = `
            <a data-bs-toggle="modal" 
            title="Click para ver tabla de precisión" 
            style="cursor: pointer;" 
            data-bs-target="#modalConvUtm" 
            onclick="table_IMRM.tablaPrecisioConvUTM(${valor_humano}, ${dinero})">
            <strong>${valor_humano.toLocaleString('es-CL', {maximumFractionDigits: decimales})}</strong>
            </a>
            `;
        } else {
            utms = valor_humano.toLocaleString('es-CL', {maximumFractionDigits: decimales});
        }
        return utms;
    },
    /* función que realiza el calculo del porcentaje del ingreso mínimo expresado en dinero */
    calculoIMRM: (porcentaje, valor_imrm) => {
        dinero = (porcentaje * valor_imrm) / 100
        return dinero;
    },
    /* función que carga tabla de infomación de la equivalencia del dinero en UTMs según decimales*/
    tablaPrecisioConvUTM: (result_utm, dinero) => {
        let $modal_body = document.querySelector('#modalConvUtm .modal-dialog .modal-content .modal-body');
        const $hdnUTMElem = document.querySelector('#hdnUTM');
        const $yearElem = document.getElementById('id_yearUTM');
        const $mesElem = document.getElementById('id_monthUTM');

        let html_tabla = `
            <div class="offset-1 col-10">
                <p class="text-justify text-primary"> 
                La suma de <strong>${table_IMRM.formatoIMRM(dinero)}</strong> 
                equivale exactamente a <strong>${result_utm.toLocaleString('es-CL', {maximumFractionDigits: 20})}</strong> UTMs.</p>
                
                <table class="table table-hover caption-top">
                    <caption>Tabla de aproximaciones según decimales requeridos</caption>
                    <thead>
                        <tr>
                            <th rowspan="3" class="align-middle text-center">U.T.M.</th>
                        </tr>
                        <tr>
                            <td colspan="2" class="text-center">Mes/Año</td>
                            <td class="text-center">Valor</td>
                        </tr>
                        <tr>
                            <th colspan="2" class="text-center">${$mesElem.options[$mesElem.selectedIndex].text} / ${$yearElem.value}</th>
                            <th class="text-center">${table_IMRM.formatoIMRM($hdnUTMElem.value)} </th>
                        </tr>
                        <tr>
                            <th class="text-center">Cant. decimales</th>
                            <th class="text-center">UTM</th>
                            <th class="text-center" colspan="2">Dinero</th>
                        </tr>
                    </thead>
                    <tbody>`;
        for (let i = 1; i < 6; i++) {
            let aux = result_utm
            let dinero = (parseInt($hdnUTMElem.value) * aux.toFixed(i)).toLocaleString('es-CL', {minimumFractionDigits: 2, maximumFractionDigits: 2})
            html_tabla += `<tr>
                    <th class="text-center bg-secondary">${i}--</th>
                    <td class="text-center">${aux.toLocaleString('es-CL', {minimumFractionDigits: i, maximumFractionDigits: i})}</td>
                    <td class="text-center" colspan="2">$ ${dinero}</td>
                </tr>`
        }
        html_tabla += `</tbody></table></div>`

        $modal_body.innerHTML = html_tabla


    },
}


if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            table_IMRM.initialize();
        }
    });
} else {
    table_IMRM.initialize();
}