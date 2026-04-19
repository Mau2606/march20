const crearDerivacion = {
    initialize: () => {

        crearDerivacion.formEstadoInicial();
        crearDerivacion.nnaTodos();
        crearDerivacion.tipoPrograma();
        crearDerivacion.contarCarateres();

        // const $formDerivacion = document.querySelectorAll('form')[0]
        //
        // // const verificaCheck = (div, msj) =>{
        // //     console.log('verificar check')
        // //      const alguno = [...div].some(o=>(o.checked));
        // //      if (!alguno){
        // //          preventDefault();
        // //          alert(`debe seleccionar al menos 1 ${msj}`)
        // //
        // //     }
        // // };
        //
        // $formDerivacion.addEventListener('submit',(e) => {
        //     const checkCausal = [...document.querySelectorAll("#divCausal input")].some(o=>(o.checked));
        //     console.log(checkCausal);
        //     if(![...document.querySelectorAll("#divCausal input")].some(o=>(o.checked))){
        //         e.preventDefault();
        //         e.stopImmediatePropagation();
        //         alert("debe seleccionar al menos una Causal de Derivación")
        //         console.log(document.querySelectorAll("#divCausal input")[0].value)
        //         document.querySelectorAll("#divCausal input")[0].setCustomValidity('Debe seleccionar 1 opción')
        //         return false;
        //     }
        //     //verificaCheck(document.querySelectorAll("#divDerecho input"), 'derecho vulnerado')
        //     //verificaCheck(document.querySelectorAll("#divObjetivo input"), 'objetivo general')
        // });

    },
    formEstadoInicial: () => {
        let fecha ='';
        const $action = document.querySelector('input[name="action"]');
        const $btnSubmit = document.querySelector('button[type="submit"]');
        const $nna = document.getElementById('id_nna');
        const $todos = document.getElementById('todos');



        if($action.value == 'edit'){
            $btnSubmit.innerHTML = '<i class="fas fa-save"></i> Actualizar ';
            fecha = document.getElementById('id_fecha_documento').value;
            // contador
            const $tipoPrograma = document.getElementById('id_tipo_programa')
            const $objMedida = document.getElementById('id_objetivos_medida');
            const $contador = document.getElementById('contador');
            const longitudMax = $objMedida.getAttribute('maxlength');
            const longitudAct = $objMedida.value.length;
            $contador.innerHTML = `Quedan ${longitudMax - longitudAct} de ${longitudMax} carácteres`;

            if ($tipoPrograma.value!='') {
                $tipoPrograma.removeAttribute('disabled');
            }

            //$fechaDoc.value = moment($fechaDoc.value,'YYYY-MM-DD').format('L');
            if($nna.value === 'Todos'){
                $todos.checked = true;
                $nna.readOnly = true;
            }
        }else {
            $btnSubmit.innerHTML = '<i class="fas fa-save"></i> Guardar ';
        }

        $('input[name="fecha_documento"]').datepicker({
                uiLibrary: 'bootstrap4',
                //iconsLibrary: 'fontawesome',
                locale: 'es-es', // español
                format: format_Date,
                calendarWeeks: false,
                disableDaysOfWeek: [0, 6],
                weekStartDay: 1,
                showOtherMonths: false,
                selectOtherMonths: true,
                modal: true,
                header: true, // muestra el encabezado
                footer: false,
                value: $action.value=='edit'?fecha:today, // establece la fecha de hoy
                disableDates: feriados,
                minDate: $action.value=='edit'? fecha:moment().subtract(1, 'd').format('DD-MM-YYYY'),
                maxDate: moment().add(30, 'd').format('DD-MM-YYYY'),
            });
    },
    nnaTodos: () => {
        const $todos = document.getElementById("todos")
        const $nna = document.getElementById('id_nna')

        const chequeo = () => {
            $nna.value = $todos.checked ? "Todos" : '';
            $nna.readOnly = $todos.checked ? true : false;
        }
        $todos.addEventListener('change', chequeo, false)
    },
    tipoPrograma: () => {
        const $linea = document.getElementById('id_linea_accion');
        const $tipoPrograma = document.getElementById('id_tipo_programa');

        $linea.addEventListener('change', () => {
            let op = $linea.options[$linea.selectedIndex].value;
            $tipoPrograma.disabled = op == 2 ? false : true;
            $tipoPrograma.setAttribute('required', op == 2 ? true : false)
            $tipoPrograma.selectedIndex = 0;
        });
    },
    contarCarateres: () => {
        const $objMedida = document.getElementById('id_objetivos_medida');
        const $contador = document.getElementById('contador');
        $objMedida.addEventListener('input', function (e) {

            const target = e.target;
            const longitudMax = target.getAttribute('maxlength');
            const longitudAct = target.value.length;
            $contador.innerHTML = `Quedan ${longitudMax - longitudAct} de ${longitudMax} carácteres`;
        });
    }
}


if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            crearDerivacion.initialize();
        }
    });
} else {
    crearDerivacion.initialize();
}