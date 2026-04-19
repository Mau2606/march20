const calculadoraUTM = {
    initialize: () => {

        let $radioUtm = document.querySelectorAll('input[type=radio][name="radioUTM"]');
        $radioUtm.forEach(radio => radio.addEventListener('change', () => {
            calculadoraUTM.cambiarCalculo(radio.value);
        }));

        document.querySelector("#btn-calculo").addEventListener('click', () => {
            calculadoraUTM.calculateUTM();
        });

        calculadoraUTM.cargarDatosUTM();
        document.querySelector("#tb_decimal").style.display = 'none';
    },

    cargarDatosUTM: () => {
        let $yy = document.getElementById('id_yearUTM').value;
        let $mm = document.getElementById('id_monthUTM');
        let $utm = document.getElementById('hdnUTM').value
        document.getElementById('cal_year').innerHTML = $yy
        document.getElementById('cal_mes').innerHTML = $mm.options[$mm.selectedIndex].text
        document.getElementById('cal_valor').innerHTML = table_IMRM.formatoIMRM($utm)
    },

    cambiarCalculo: (op = 1) => {
        let $mtuElem = document.querySelector('#divMTU')
        let $utmElem = document.querySelector('#divUTM')
        let $txtMtuElem = document.querySelector('#id_MoneyToUTM')
        let $txtUtmElem = document.querySelector('#id_UTMToMoney')
        let $calResult = document.querySelector('#cal_result')
        let $calInput = document.querySelector('#cal_input')
        let $tableDecimal = document.querySelector("#tb_decimal")
        let $btnCalculo = document.querySelector('#btn-calculo')

        $calResult.innerHTML = ''
        $calResult.style.display = 'none'
        $calInput.style.display = 'none'
        $tableDecimal.innerHTML = ''

        if (op == 1) {
            $mtuElem.style.display = 'block'
            $utmElem.style.display = 'none'
            $btnCalculo.innerHTML = '<b>Calcular UTMs</b>'

            $txtMtuElem.value = ''
            $txtMtuElem.focus()
        }

        if (op == 2) {
            $mtuElem.style.display = 'none'
            $utmElem.style.display = 'block'
            $btnCalculo.innerHTML = '<b>Calcular Dinero</b>'
            $txtUtmElem.value = ''
            $txtUtmElem.focus()
        }
    },

    calculoUTMPrecision: (dinero, utm) => {
        let aux = parseInt(dinero) / parseInt(utm);
        html_table = `<table class="table text-primary">
                            <thead>
                            <tr>
                                <th scope="col"># Decimales</th>
                                <th scope="col">UTMs</th>
                                <th scope="col">Dinero</th>
                            </tr>
                            </thead>
                            <tbody>`
        for (let i = 1; i < 6; i++) {
            let dinero_human = (parseInt(utm) * aux.toFixed(i)).toLocaleString('es-CL', {
                minimumFractionDigits: 2,
                maximumFractionDigits: 2
            })
            html_table += `<tr>
                            <th class="text-center">${i}</th>
                            <td class="text-center">${aux.toLocaleString('es-CL', {
                minimumFractionDigits: i,
                maximumFractionDigits: i
            })}</td>
                    <td class="text-center" colspan="2">$ ${dinero_human}</td>
                </tr>`
        }
        html_table += `</tbody></table>`
        return html_table
    },

    calculateUTM: () => {
        let $txtMtuElem = document.querySelector('#id_MoneyToUTM')
        let $txtUtmElem = document.querySelector('#id_UTMToMoney')
        let $radioUtmElem = document.querySelector('#id_radioUTM_0')
        //let $radioMoneyElem = document.querySelector('#id_radioUTM_1')
        let $hdnUTMElem = document.querySelector('#hdnUTM')
        let $calResult = document.querySelector('#cal_result')
        let $calInput = document.querySelector('#cal_input')
        let $tableDecimal = document.querySelector("#tb_decimal")

        $calResult.style.display = 'none'
        $calInput.style.display = 'none'
        $calResult.className = ''
        $calResult.setAttribute('class','text-success w-100 border-2 border-bottom border-success mt-3 p-2')
        $tableDecimal.innerHTML = ''


        if ($radioUtmElem.checked) {
            if ($txtMtuElem.value > 0) {
                $calResult.style.display = 'block';
                if (!Number.isInteger(parseFloat($txtMtuElem.value))) {
                    $calResult.className = ''
                    $calResult.setAttribute('class','text-warning border border-warning bg-danger mt-3 p-2')
                    $calResult.innerHTML = "Formato No válido"
                } else if (parseFloat($txtMtuElem.value) < 1 || parseFloat($txtMtuElem.value) > 15000000) {
                    $calResult.className = ''
                    $calResult.setAttribute('class','text-warning border border-warning bg-danger mt-3 p-2')
                    $calResult.innerHTML = "La cifra debe estar 1 y 15 millones"
                } else {
                    dinero = `<strong>${table_IMRM.formatoIMRM($txtMtuElem.value)}</strong> es equivalente exacatamente a :`;
                    utms = `<strong>${table_IMRM.calculoUtms($txtMtuElem.value, $hdnUTMElem.value, 20, 2)}</strong>`;
                    $calInput.innerHTML = dinero;
                    $calResult.innerHTML = `${utms} UTMs`;
                    $calInput.style.display = 'block';
                    $tableDecimal.innerHTML = calculadoraUTM.calculoUTMPrecision($txtMtuElem.value, $hdnUTMElem.value);
                }
            } else {
                $calResult.className = ''
                $calResult.setAttribute('class','text-warning border border-warning bg-danger mt-3 p-2')
                $calResult.innerHTML = "Ingrese Dinero";
                $txtMtuElem.focus();
            }
        }else{

            if ($txtUtmElem.value > 0) {
                if (isNaN($txtUtmElem.value)) {
                    $calResult.className = '';
                    $calResult.setAttribute('class','text-warning border border-warning bg-danger mt-3 p-2');
                    $calResult.innerHTML = "Formato No válido";
                    $calResult.style.display = 'block';

                } else if (parseFloat($txtUtmElem.value) < 1 || parseFloat($txtUtmElem.value) > 1000) {
                    $calResult.className = '';
                    $calResult.setAttribute('class','text-warning border border-warning bg-danger mt-3 p-2');
                    $calResult.innerHTML = "La cifra debe estar 1.00 y 1000.00 Utms";
                    $calResult.style.display = 'block';
                } else {
                    utms = `<strong>${$txtUtmElem.value}</strong> UTMs es equivalente exacatamente a :`;
                    dinero = ($txtUtmElem.value * $hdnUTMElem.value).toLocaleString('es-CL', {style: 'currency', currency: 'CLP', minimumFractionDigits: 3, maximumFractionDigits: 3});
                    $calInput.innerHTML = `${utms}`;
                    $calResult.innerHTML = dinero;
                    $calInput.style.display = 'block';
                    $calResult.style.display = 'block';
                }
            } else {
                $calResult.className = '';
                $calResult.setAttribute('class','text-warning border border-warning bg-danger mt-3 p-2');
                $calResult.innerHTML = "Ingrese UTMs";
                $calInput.style.display = 'block';
                $txtUtmElem.focus();
            }
        }
    },
}


if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            calculadoraUTM.initialize();
        }
    });
} else {
    calculadoraUTM.initialize();
}