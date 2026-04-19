$(document).ready(function () {
    $('.bloque').on('click', function () {
        $('#bloque').html($(this).data("bloke"));
    });

    $('input[name="fecha"]').datepicker({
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
        value: today, // establece la fecha de hoy
        disableDates: feriados,
        //minDate: moment().subtract(15, 'd').format('DD/MM/YYYY'),

    });

});