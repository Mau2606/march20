const selectUTMs = {
    initialize: () => {

        const today = new Date();
        const mm = today.getMonth() + 1; //January is 0!
        const yy = today.getFullYear();
        selectUTMs.changeYear(mm);

        document.getElementById('id_yearUTM').addEventListener('change', () => {
            selectUTMs.changeYear();
        });

        document.getElementById('id_monthUTM').addEventListener('change', () => {
            selectUTMs.changeMonth();
        });

    },

    UTMs: () => {
        return utms_dict;
    },


    changeYear: (month = 0) => {
        const $yearElem = document.getElementById('id_yearUTM');
        const $mesElem = document.getElementById('id_monthUTM');
        const $utmElem = document.getElementById('valor_utm');

        for (let i = $mesElem.options.length; i >= 0; i--) {
            $mesElem.remove(i);
        }

        const agregar = (year = selectUTMs.initialize.year) => {
            const $mesElem = document.getElementById('id_monthUTM');

            const valores = selectUTMs.UTMs().filter(function (element) {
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
            const utm_valores = selectUTMs.UTMs().filter(function (element) {
                return element.year === parseInt($yearElem.value) && element.month === parseInt($mesElem.value);
            });
            $utmElem.innerHTML = "$ " + utm_valores[0].utm.toLocaleString()
        }else{
            $utmElem.innerHTML = "Elija mes"
        }

    },

    changeMonth: (year = 2022) => {
        const $yearElem = document.getElementById('id_yearUTM').value;
        const $mesElem = document.getElementById('id_monthUTM').value;
        const $utmElem = document.getElementById('valor_utm');

        const utm_valores = selectUTMs.UTMs().filter(function (element) {
            return element.year === parseInt($yearElem) && element.month === parseInt($mesElem);
        });
        console.log(utm_valores)
        if (utm_valores.length>0 && Array.isArray(utm_valores)) {
            $utmElem.innerHTML = "$ " + utm_valores[0].utm.toLocaleString();
            selectUTMs.drawtable(utm_valores[0].utm);
        }else{
            $utmElem.innerHTML = 'Elija mes';
        }
    },
    drawtable: (utm)=>{
        const $tbody = document.querySelector('#tbody_utm');
        let tabla = '';
        for (let i = 1; i < 11; i++){
            tabla += '<tr class="'+(i % 2 == 0 ?'table-primary':'')+'">';
            tabla += '<td>' + i.toFixed(2) + '</td><td>' + (new Intl.NumberFormat("de-DE").format((i*utm))) + '</td>' +
                     '<td>' + (i+10).toFixed(2) + '</td><td>' + (new Intl.NumberFormat("de-DE").format(((i+10)*utm))) + '</td>' +
                     '<td>' + (i+20).toFixed(2) + '</td><td>' + (new Intl.NumberFormat("de-DE").format(((i+20)*utm))) + '</td>' +
                     '<td>' + (i+30).toFixed(2) + '</td><td>' + (new Intl.NumberFormat("de-DE").format(((i+30)*utm))) + '</td>' +
                     '<td>' + (i+40).toFixed(2) + '</td><td>' + (new Intl.NumberFormat("de-DE").format(((i+40)*utm))) + '</td>' +
                     '<td>' + (i+50).toFixed(2) + '</td><td>' + (new Intl.NumberFormat("de-DE").format(((i+50)*utm))) + '</td>' +
                     '<td>' + (i+60).toFixed(2) + '</td><td>' + (new Intl.NumberFormat("de-DE").format(((i+60)*utm))) + '</td>' +
                     '<td>' + (i+70).toFixed(2) + '</td><td>' + (new Intl.NumberFormat("de-DE").format(((i+70)*utm))) + '</td>' +
                     '<td>' + (i+80).toFixed(2) + '</td><td>' + (new Intl.NumberFormat("de-DE").format(((i+80)*utm))) + '</td>' +
                     '<td>' + (i+90).toFixed(2) + '</td><td>' + (new Intl.NumberFormat("de-DE").format(((i+90)*utm))) + '</td>';
            tabla += '</tr>'
        }

        $tbody.innerHTML = tabla;


    }
}

if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            selectUTMs.initialize();
        }
    });
} else {
    selectUTMs.initialize();
}