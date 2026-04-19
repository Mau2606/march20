const url = '/redes/institucion/add/';
const $btnRegional = document.getElementById('btnRegional');
const $divRegional = document.getElementById('divRegional');
const $hdnAction = document.getElementsByName('action')[0];

const instForm = {
    initialize: () => {

        $('.select2').select2({
            theme: "bootstrap4",
            language: 'es'
        });

        if ($hdnAction.value == "inst_add") {
            $("#id_territorio").empty();
            $("#id_comuna").empty();
            $("#id_comuna").append($("<option>", {value: '', text: 'Seleccione Región'}));
        }

        if ($hdnAction.value == "inst_edit") {
            $fono_arr = document.getElementById('id_fono').value
            if ($fono_arr.length > 0)
                instForm.agregar_fonos($fono_arr)

            let url_get = window.location.href
            arr_href = url_get.split('/')
            id=arr_href[6]


            $.ajax({
                url: window.location.pathname,
                type: "post",
                data: {
                    'action': 'region_comuna',
                    'id': id
                },
                dataSrc: "",
                headers: {
                    'X-CSRFToken': getCookie('csrftoken')
                },
            }).done(function (data) {
                console.log(data.comuna)
                select_region.val(data.comuna.region.id).trigger('change.select2');
            });

        }


        select_region.on('change', function () {
            let selectedOption = this.options[this.selectedIndex].value;
            instForm.sel_change_comuna(selectedOption, url)
        });

        // $('select[name="provincia"]').on('change', function () {
        //     let selectedOption = this.options[this.selectedIndex].value;
        //     instForm.sel_change_comuna(selectedOption, url)
        // });

        select_comuna.on('change', function () {
            let selectedOption = this.options[this.selectedIndex].value;
            $divRegional.style.display = selectedOption !== '' ? 'block' : 'none';
            select_territorio.val([selectedOption]).trigger("change");
        });

        document.getElementById('btn_add_fono').addEventListener('click', (e) => {
            e.preventDefault();
            instForm.agregar_fono();
        });


        $("#btnRegional").click(function () {
            if ($("#btnRegional").is(':checked')) {
                $("#id_territorio > option").prop("selected", "selected");
                $("#id_territorio").trigger("change");
                $("#id_territorio option[value='']").remove();
            } else {
                $("#id_territorio").val(null).trigger("change");
            }
        });

    },
    /* region, provincia, comuna y territorio
    sel_change_provincia: (id, url) => {

        let options = '<option value="">Seleccione una Región</option>';
        if (id === '') {
            //$('select[name="region"]').html(options_region);
            select_provincia.html(options);
            select_comuna.html(options);
            select_territorio.html('');
            return false;
        }
        $.ajax({
            url: url,
            type: 'POST',
            data: {
                'action': 'filter_region_id',
                'id': id
            },
            dataType: 'json',
            headers: {
                'X-CSRFToken': csrftoken
            }
        }).done(function (data) {
            if (!data.hasOwnProperty('error')) {
                select_provincia.html('').select2({
                    theme: "bootstrap4",
                    language: 'es',
                    data: data
                });
                select_provincia.val()
                instForm.sel_change_comuna(select_provincia.val(),select_region.val(), url);
                return false;
            }
            message_error(data.error);
        }).fail(function (jqXHR, textStatus, errorThrown) {
            alert(textStatus + ': ' + errorThrown);
        }).always(function (data) {
            //select_products.html(options);
        });

    },
*/

    sel_change_comuna: (id_reg, url) => {
        $.ajax({
            url: url,
            type: 'POST',
            data: {
                'action': 'filter_comuna_x_region',
                'id_reg': id_reg
            },
            dataType: 'json',
            headers: {
                'X-CSRFToken': csrftoken
            }
        }).done(function (data) {
            if (!data.hasOwnProperty('error')) {
                select_comuna.html('').select2({
                    theme: "bootstrap4",
                    language: 'es',
                    data: data
                });
                select_territorio.html('').select2({
                    theme: "bootstrap4",
                    language: 'es',
                    data: data
                });
                return false;
            }
            message_error(data.error);
        }).fail(function (jqXHR, textStatus, errorThrown) {
            alert(textStatus + ': ' + errorThrown);
        }).always(function (data) {
            //select_products.html(options);
        });

    },

    /* agregar teléfonos */

    agregar_fonos: (fonos) => {
        arr_fono = fonos.split(',')
        console.log(arr_fono)
        arr_fono.forEach((ele) => {
            $lista_fono.appendChild(instForm.crear_elemento_li(ele))
        });

    },

    agregar_fono: () => {
        let fono = $sel_pre.value + $input_fono.value;

        // verificar si está vacío
        if ($input_fono.value.trim().length == 0) {
            instForm.mensaje("ingrese fono");
            $input_fono.focus
            return false;
        }

        // validar nro. máximo de elementos
        let elementos_lista = $lista_fono.getElementsByTagName("li");
        if (elementos_lista.length > 4) {
            instForm.mensaje("Puede agregar un máximo de 5 números");
            return false;
        }

        // validar que sea fono
        numero = /([2-9]{1}[0-9]{7})$/g.test(fono);
        if (!numero) {
            instForm.mensaje("Formato de telefono no válido");
            $input_fono.select();
            return false;
        }

        // validar que no exista en listado
        for (let i = 0; i < elementos_lista.length; i++) {
            if (elementos_lista[i].innerText.replaceAll(' ', '') == fono) {
                instForm.mensaje('El número ya existe en la lista');
                return false;
            }

        }

        // añadir fono al listado
        $lista_fono.appendChild(instForm.crear_elemento_li(fono))
        instForm.agregar_fono_hdn(fono);

        //instForm.mensaje('Fono agregado con éxito', 'éxito')
        $sel_pre.value = "+569";
        $input_fono.value = "";
        $input_fono.focus();
        return false;
    },

    crear_elemento_li: (fono) => {
        let li = document.createElement('li');
        li.id = fono;
        li.innerHTML = instForm.format_nro_li(fono) + "<span class='badge badge-danger badge-pill delete' onclick='instForm.eliminar_fono(this)'><i class='far fa-trash-alt'></i></span>";
        li.classList = "list-group-item d-flex justify-content-between align-items-center";
        return li;
    },

    agregar_fono_hdn: (fono) => {
        if ($hdnfono.value.length == 0) {
            $hdnfono.value = fono;
        } else {
            $hdnfono.value += `,${fono}`;
        }
    },

    eliminar_fono: (elemento) => {
        const id = elemento.parentNode.getAttribute("id");
        instForm.quitar_fono_hdn(id);
        node = document.getElementById(id);
        node.parentNode.removeChild(node);
    },

    quitar_fono_hdn: (fono) => {
        let arr_fono = $hdnfono.value.split(',')
        let new_arr_fono = arr_fono.filter((item) => item !== fono);
        $hdnfono.value = '';
        new_arr_fono.forEach(element => {
            instForm.agregar_fono_hdn(element)
        });
    },

    format_nro_li: (fono) => {
        return `${fono.slice(0, 3)} 
                ${fono.slice(3, 4)} 
                ${fono.slice(4, 8)}
                ${fono.slice(8, 12)}`
    },

    mensaje: (msj, tipo = 'error') => {
        alert(msj);
    },
    /* fin agregar teléfonos */


}


if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            instForm.initialize();
        }
    });
} else {
    instForm.initialize();
}