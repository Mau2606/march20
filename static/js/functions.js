/*** add active class and stay opened when selected ***/
// var url = window.location;
//
// // for sidebar menu entirely but not cover treeview
// $('ul.nav-sidebar a').filter(function() {
//     if (this.href) {
//         return this.href == url || url.href.indexOf(this.href) == 0;
//     }
// }).addClass('active');
//
// // for the treeview
// $('ul.nav-treeview a').filter(function() {
//     if (this.href) {
//         return this.href == url || url.href.indexOf(this.href) == 0;
//     }
// }).parentsUntil(".nav-sidebar > .nav-treeview").addClass('menu-open').prev('a').addClass('active');

function parpadeoText(){
    let StextParpadeo = document.getElementById('text-parpadeo');
    setInterval(function () {
        StextParpadeo.style.visibility = (StextParpadeo.style.visibility == 'hidden'?'':'hidden');
    },500);
}

const preload = `
    <div class="d-flex justify-content-center m-5 flex-column">
        <div class="">
            <div class="spinner-border text-success" style="width: 3rem; height: 3rem;" role="status"></div>
        </div>
        <div class="mt-1" id="text-parpadeo">
            <strong class="text-success">Cargando...</strong>
        </div>
   </div>
`;



function toggleMayusMinus(cadena, tipoConvert = 1) {
    return tipoConvert == 1 ? cadena.toUpperCase().trim() : cadena.toLowerCase().trim();
}

function format_phone(phones, tipo = 1) {
    const formato = (phones, tipo) => {
        let icon_phone = phones.slice(3, 4) == '9' ? '<i class="fas fa-sm fa-mobile-alt"></i>' : '<i class="fas fa-sm fa-phone-alt"></i>';
        let phone = tipo == 1 ? `${icon_phone}` : '';
        phone += `${phones.slice(0, 3)} ${phones.slice(3, 4)} ${phones.slice(4, 8)} ${phones.slice(8, 12)}`;
        return phone;
    }
    if (phones != null) {
        const arr_phones = phones.split(',')
        let format_phones = ''
        arr_phones.forEach((ele) => {
            format_phones += `
                <li class="list-group-item border-0 p-1">
                ${formato(ele, tipo)}
                <button type="button" class="btn btn-link btn-xs copiar far fa-copy pr-3" data-clipboard-text="${ele}" title="Click para copiar"></button>
                </li>
                `
        })


        return format_phones
    } else {
        return `<li class="list-group-item text-bold text-secondary border-0 p-1" title="No registra">N/R</li>`
    }

}

function format_emails(emails, tipo = 1) {
    let cont = 0;
    if (emails != null) {
        const arr_emails = emails.split(',')
        let format_emails = ''
        if (tipo == 1) {
            arr_emails.forEach((ele) => {
                format_emails += `
                <li class="list-group-item border-0 p-1">
                    <i class="far fa-sm fa-envelope"></i>&nbsp;
                    <span class="text-primary">${ele}</span> 
                    <button type="button" 
                        class="btn btn-link btn-xs text-success copiar far fa-copy pr-3 copiar"
                        data-clipboard-text="${ele}" data-bs-toggle="tooltip" title="Copiar a "${ele}" portapapeles">
                    </button>
                </li>
                `
                cont++;
            })
        } else {
            arr_emails.forEach((ele) => {
                format_emails += `
                <li class="list-group-item border-0 p-1">
                    <span class="text-secondary">${ele}</span> 
                    <button type="button" 
                        class="btn btn-link btn-xs text-primary copiar far fa-copy pr-3 copiar"
                        data-clipboard-text="${ele}" data-bs-toggle="tooltip" title="Copiar a "${ele}" portapapeles">
                    </button>
                </li>
                `
                cont++;
            })
        }
        return format_emails
    } else {
        return `<li class="list-group-item text-bold text-secondary border-0 p-1">No registra</li>`
    }
}

function rut_format(rut) {
    let largo = rut.length
    let numero_copy = rut.substring(0, largo - 1)
    let numero = parseInt(numero_copy).toLocaleString('es-CL')
    let dv = rut[largo - 1]
    let html = `<span class="italic text-info">${numero}-${dv}</span> 
                <button type="button" 
                        class="btn btn-link btn-xs copiar far fa-copy pr-3" data-clipboard-text="${numero_copy}">
                </button>`;
    return html;
}

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            // Does this cookie string begin with the name we want?
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

const csrftoken = getCookie('csrftoken');


function message_error(obj) {
    var html = '';
    if (typeof (obj) === 'object') {
        html = '<ul class="text-left">';
        $.each(obj, function (key, value) {
            html += '<li>' + key + ': ' + value + ''
        });
        html += '</ul>'
    } else {
        html += '<p>' + obj + '</p>'
    }
    Swal.fire({
        title: 'Error!',
        html: html,
        icon: 'error'
    });

}


function submit_with_ajax(url, title, content, parameters, callback) {
    $.confirm({
        theme: 'material',
        title: title,
        icon: 'fa fa-info',
        content: content,
        columnClass: 'small',
        typeAnimated: true,
        cancelButtonClass: 'btn-primary',
        draggable: true,
        dragWindowBorder: false,
        buttons: {
            info: {
                text: "Si",
                btnClass: 'btn-primary',
                action: function () {
                    $.ajax({
                        url: url, //window.location.pathname
                        type: 'POST',
                        data: parameters,
                        dataType: 'json',
                        processData: false,
                        contentType: false,
                        headers: {
                            'X-CSRFToken': csrftoken
                        }
                    }).done(function (data) {
                        if (!data.hasOwnProperty('error')) {
                            callback(data);
                            return false;
                        }
                        message_error(data.error);
                    }).fail(function (jqXHR, textStatus, errorThrown) {
                        alert(textStatus + ': ' + errorThrown);
                    }).always(function (data) {

                    });
                }
            },
            danger: {
                text: "No",
                btnClass: 'btn-red',
                action: function () {

                }
            },
        }
    })
}

function onblur_with_ajax(url, parameters, callback) {
    $.ajax({
        url: url, //window.location.pathname
        type: 'POST',
        data: parameters,
        dataType: 'json',
        headers: {'X-CSRFToken': csrftoken}
    }).done(function (data) {
        console.log(data);
        if (!data.hasOwnProperty('error')) {
            //callback();
            return false;
        }
        callback(data.error);
    }).fail(function (jqXHR, textStatus, errorThrown) {
        alert(textStatus + ': ' + errorThrown);
    }).always(function (data) {

    });
}

function badgeColorItem(items, color) {
    let html = '';
    item_arr = typeof items == 'string' ? items.split(',') : items;
    item_arr.forEach((ele) => {
        html += `<span class="badge badge-${color}">${ele}</span> `;
    });
    return html;
};

$(function () {

    var url = window.location;
    // for single sidebar menu
    $('ul.nav-sidebar a').filter(function () {
        return this.href == url;
    }).addClass('active');

    // for sidebar menu and treeview
    $('ul.nav-treeview a').filter(function () {
        return this.href == url;
    }).parentsUntil(".nav-sidebar > .nav-treeview")
        .css({'display': 'block'})
        .addClass('menu-open').prev('a')
        .addClass('active');


    $(".val_run")
        .rut({formatOn: 'keyup', validateOn: 'change'})
        .on('rutInvalido', function () {
            Swal.fire({
                title: 'Error!',
                html: 'El RUN ingresado no es válido',
                icon: 'error'
            });
            $(this).val("").focus()
            return false;
        })
        .on('rutValido', function () {
            if ($("form input[name='action']").val() === 'add') {
                var parameters = {'action': 'val_run', 'run': $(this).val()};
                onblur_with_ajax(window.location.pathname, parameters, function (id) {
                    window.location.replace(`/user/update/${id}/`)
                    // Swal.fire({
                    //     title: 'Error!',
                    //     html: error,
                    //     icon: 'error',
                    //     confirmButtonColor: '#3085d6',
                    //     confirmButtonText: 'Continuar'
                    // }).then((result) => {
                    //     if (result.isConfirmed) {
                    //         location.reload();
                    //     }
                    // });
                });
            }
        });


    $('#id_rit_0').addClass("mr-2");
    $('#id_rit_2').addClass("ml-2");


    const clipboard = new ClipboardJS('.copiar');


    clipboard.on('success', function (e) {

        let texto = "<strong><i style='font-size: small'>\" " + e.text + "\"</i></strong><hr> Se ha copiado  con éxito al portapapeles"
        console.log(texto);
        const Toast = Swal.mixin({
            toast: true,
            position: 'top-end',
            showConfirmButton: false,
            timer: 3000,
            timerProgressBar: true,
            didOpen: (toast) => {
                toast.addEventListener('mouseenter', Swal.stopTimer)
                toast.addEventListener('mouseleave', Swal.resumeTimer)
            }
        })

        Toast.fire({
            icon: 'success',
            title: texto
        })
        e.clearSelection()
    });
    clipboard.on('error', function (e) {
        console.log(e);
    });


});


