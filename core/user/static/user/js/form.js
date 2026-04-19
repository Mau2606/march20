$(function () {
    $('.select2').select2({
        theme: 'bootstrap4',
        language: 'es',
        maximumSelectionLength: 1,
        placeholder: 'Seleccionar...'
    });

    //Datemask dd-mm-yyyy
    new GijgoDatePicker(document.getElementById('id_fecha_cumple'), {
        //calendarWeeks: true,
        locale: 'es-es',
        format: 'dd/mm/yyyy',
        uiLibrary: 'bootstrap4',
        iconsLibrary: 'fontawesome',
        showOtherMonths: true,
        selectOtherMonths: true,
        weekStartDay: 1,
        calendarWeeks: false,
        modal: true,
        header: true, // muestra el encabezado
        footer: false,
    });


    // Oculta el estado en formulario de creación
    $("input[data-bootstrap-switch]").each(function () {
        $(this).bootstrapSwitch('state', $(this).prop('checked'));
    })

    // Oculta el estado en formulario de creación
    if ($("input[name='action']").val() === 'add') {
        $('#id_groups').val(['1']).trigger('change')
        $(".estado").hide();
    }

    if ($("form input[name='action']").val() === 'edit') {
        $("input[name='username']")
            .prop('disabled', 'disabled')
            .css({'background-color': 'white', 'font-weight': 'bolder'});
        $("input[name='first_name']").focus();
    }


    // $(".val_run")
    //     .rut({formatOn: 'keyup', validateOn: 'change'})
    //     .on('rutInvalido', function () {
    //         Swal.fire({
    //             title: 'Error!',
    //             html: 'El RUN ingresado no es válido',
    //             icon: 'error'
    //         });
    //         $(this).val("").focus()
    //         return false;
    //     })
    //     .on('rutValido', function () {
    //         if($("form input[name='action']").val() === 'add') {
    //             var parameters = {'action':'val_run', 'run':$(this).val()};
    //             onblur_with_ajax(window.location.pathname, parameters, function(error){
    //                 Swal.fire({
    //                     title: 'Error!',
    //                     html: error,
    //                     icon: 'error',
    //                     confirmButtonColor: '#3085d6',
    //                     confirmButtonText: 'Continuar'
    //                 }).then((result) => {
    //                     if (result.isConfirmed) {
    //                         location.reload();
    //                       }
    //                 });
    //             });
    //         }
    //     });
    //
    // if($("form input[name='action']").val() === 'edit'){
    //     $("input[name='username']")
    //         .prop('disabled','disabled')
    //         .css({'background-color':'white', 'font-weight': 'bolder'});
    //     $("input[name='first_name']").focus();
    // }

    // if($("form input[name='action']").val() === 'edit_profile'){
    //     $("input[name='username'], #id_unidad, #id_cargo")
    //         .prop('disabled','disabled')
    //         .css({'background-color':'white', 'font-weight': 'bolder'});
    //     $("input[name='first_name']").focus();
    // }


});
// Causa, Sala, Servicio, A. Publico y Cumplimiento
const UnidadesCargo = {
    1: 'Administrativo Axuliar',
    2: 'Administrativo Tercero',
    3: 'Administrativo Segundo',
    4: 'Administrativo Primero',
    5: 'Administrativo Jefe',
    6: 'Jefe de Unidad',
}

const Administrador = {7: 'Administrador'}
const ConsejoTecnico = {8: 'Consejo Técnico'}
const Juez = {9: 'Juez'}

const formUser = {
    initialize: () => {
        let $unidad = document.getElementById('id_unidad');
        $unidad.addEventListener('change', () => {
            formUser.selUnidadCargo($unidad.value)
        });

    },


    selUnidadCargo: (unidad) => {

        let $cargo = document.getElementById('id_cargo')

        let cargaSelect = (opc) => {
            $cargo.innerHTML = "";
            Object.entries(opc).forEach(([key, value]) => {
                $cargo.options.add(new Option(value, key));
            });
        };

        $cargo.disabled = false;
        if (unidad >= 1 && unidad <= 5) {
            cargaSelect(UnidadesCargo)
        }
        if (unidad == 6) {
            cargaSelect(Administrador)
            $cargo.disabled = true;
        }
        if (unidad == 7) {
            cargaSelect(ConsejoTecnico)
            $cargo.disabled = true;
        }
        if (unidad == 8) {
            cargaSelect(Juez)
            $cargo.disabled = true;
        }
    }
}


if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            formUser.initialize();
        }
    });
} else {
    formUser.initialize();
}