function format_phone(phones) {
    let cont = 0;
    const formato = (phone) => {
        let icon_phone = phone.slice(3, 4) == '9' ? '<i class="bx bx-mobile-alt text-info"></i>' : '<i class="bx bx-phone text-info"></i>';
        return `${icon_phone} ${phone.slice(0, 3)} ${phone.slice(3, 4)} ${phone.slice(4, 8)} ${phone.slice(8, 12)}`;
    }

    if (phones != null) {
        const arr_phones = phones.split(',')
        let format_phones = '<div class="d-flex flex-wrap justify-content-around align-content-start">'
        arr_phones.forEach((ele) => {
            format_phones += `
                <div>
                <span class="text-success" id="fono${cont}">${formato(ele)}</span> 
                <button type="button" class="btn btn-xs bx bx-copy-alt pr-3 btn-copy text-primary" data-clipboard-target="#fono${cont}" data-bs-toggle="tooltip" title="Copiar telefono a portapapeles"></button>
                </div>
                `
            cont++;
        })
        format_phones += '</div>'
        return format_phones
    } else {
        return `<li class="list-group-item text-bold text-secondary border-0 p-1">No registra</li>`
    }

}

function format_emails(emails) {
    let cont = 0;
    if (emails != null) {
        const arr_emails = emails.split(',')
        let format_emails = '<div class="d-flex flex-wrap justify-content-around align-content-start">'
        arr_emails.forEach((ele) => {
            format_emails += `
                <div>
                    <span class="text-primary" id="email${cont}">${ele}</span> 
                    <button type="button" class="btn btn-xs bx bx-copy-alt pr-3 btn-copy text-primary" data-clipboard-target="#email${cont}" data-bs-toggle="tooltip" title="Copiar ${ele} a portapapeles"></button>
                </div>
                `
            cont++;
        })
        format_emails +='</div>';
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
    let html = `<span class="italic text-primary float-left"> ${numero}
                    <span class="italic text-secondary float-left">-${dv}</span> 
                    <button type="button" 
                        class="btn btn-xs bx bx-copy-alt pr-3 btn-copy float-left text-primary" 
                        data-clipboard-text="${numero_copy}">
                    </button>
                </span>
                `;
    return html;
}


const searchInstitucion = {

    initialize: () => {
        $('#id_inst').select2({
            theme: "bootstrap-5",
            placeholder : "Escriba institución para filtrar",
            minimumResultsForSearch: 20,
        }).on("select2:select", function (e) {

            let selected_element = $(e.currentTarget);
            let select_val = selected_element.val();
            if (select_val != '') {
                searchInstitucion.spinner();
                let sel = $('#id_inst :selected').val();
                searchInstitucion.buscarDatosInstitucion(sel)
            }
        });

    },

    buscarDatosInstitucion: (id_inst) => {

        let datos_inst = inst_dict.find((element) => {
            return element.id == id_inst;
        });

        let profesionales = pro_dict.filter((ele)=>{
            return ele.institucionId.id == id_inst
        })


        setTimeout(function () {
            searchInstitucion.drawInstitucion(datos_inst);
            searchInstitucion.tabla_pro(profesionales)
        }, 500);


    },

    drawInstitucion: (ins) => {

        let div_inst = document.getElementById('div_institucion');

        let span_ins = `<b>${ins.nombre.toUpperCase()}</b> ubicado en ${ins.direccion}, comuna de ${ins.comuna.nombre}, fono: ${ins.fono}, 
              email: ${ins.emails.split(',')[0]}`;

        const competencia = (comunas) => {
            let divComp = `<div class="d-flex flex-wrap justify-content-between align-items-start p-1 gap-1">`;
            comunas.forEach((ele) => {
                divComp+=`<div class="text-success border border-success rounded p-1"><b>${ele.nombre}</b></div>`
            });
            divComp += `</div>`;

            return divComp;
        }

        let rut_sitfa = ins.rut_sitfa != ''? rut_format(ins.rut_sitfa):'No registra'

        let html = `
                <table class="table table-sm">
                    <tbody>
                        <tr>
                            <td colspan="3" class="text-end text-secondary fst-italic form-text">
                                <span class="fw-bolder">Ult. Actualización:</span>
                                ${ins.ult_actualizacion}
                            </td>
                        </tr>
                        <tr>
                            <td  colspan="3">
                                <span class="text-start w-100 fw-bolder">Nombre:</span>
                                <h6 class="text-bold text-secondary">
                                    <span id="inst_nombre">${ins.nombre}</span> &nbsp;
                                    <span class="btn btn-xs bx bx-copy-alt btn-copy text-warning" data-clipboard-target="#inst_nombre" data-bs-toggle="tooltip" title="Copiar Nombre a portapapeles"></span> &nbsp;
                                    <span class="btn btn-xs bx bx-clipboard btn-copy text-success" data-clipboard-target="#inst_todos" data-bs-toggle="tooltip" title="Copiar todos los datos a portapapeles"></span>
                                </h6>
                            </td>
                        </tr>
                        <tr>
                            <td colspan="2">
                            <div class="text-start w-100 fw-bolder">RUT SITFA:</div>
                                <span>${rut_sitfa}</span>
                            </td>
                              <td rowspan="4" colspan="1" style="max-width: 15rem;" >
                                <div class="text-right w-100 fw-bolder mb-3">Competencia territorial:</div>
                                ${competencia(ins.territorio)}
                            </td>
                        </tr>
                        <tr>
                            <td colspan="2">
                                <div class="text-start w-100 fw-bolder">Dirección:</div>
                                <span id="inst_dom">${ins.direccion}, ${ins.comuna.nombre}</span>
                                <span class="btn btn-xs bx bx-copy-alt btn-copy text-primary" data-clipboard-target="#inst_dom" data-bs-toggle="tooltip" title="Copiar dirección a portapapeles"></span>
                            </td>
                        </tr>
                        <tr>
                            <td colspan="2">
                                <span class="text-start w-100 fw-bolder">Email:</span>
                                <ul class="list-group list-group-horizontal-md">
                                    ${format_emails(ins.emails)}
                                </ul>
                            </td>
                        </tr>
                        <tr>
                            <td colspan="2">
                                <span class="text-start w-100 fw-bolder">Fonos:</span>
                                <ul class="list-group list-group-horizontal-md">
                                    ${format_phone(ins.fono)}
                                </ul>
                            </td>
                        </tr>
                        <tr>
                            <td colspan="3" class="pt-3">
                                <h4 class="text-danger text-start mt-2">Listado de Profesionales</h4>
                                        <div class="table-responsive">
                                            <table class="table" id="tb_pro">
                                                 <thead>
                                                    <tr>
                                                      <th>Nombre</th>
                                                      <th>RUN</th>
                                                      <th scope="col">Cargo</th>
                                                      <th scope="col">Email</th>
                                                      <th scope="col">Fono</th>
                                                    </tr>
                                                  </thead>
                                                  <tbody>
    
                                                  </tbody>
                                            </table>
                                        </div>
                            </td>
                        </tr>
                        <tr>
                            <td colspan="3">
                                <span class="text-black w-100 text-center" style="/*font-size: 1px; color: #e9ecef;*/" id="inst_todos">${span_ins}</span> &nbsp
                            </td>
                        </tr>
                    </tbody>
                </table>
        `;
        div_inst.innerHTML = html


    },


    tabla_pro: (data) => {
        let datos = data;
        $('#tb_pro').DataTable({
            paging: false,
            ordering: false,
            responsive: true,
            autoWidth: false,
            destroy: true,
            deferRender: true,
            data: datos,
            columns: [
                {"data": "nombre_completo"},
                {"data": "run"},
                {"data": "cargo.pro"},
                {"data": "email"},
                {"data": "fono"},
            ],
            columnDefs: [
                {
                    targets: -4,
                    class: 'text-uppercase',
                    render: function (data, type, row) {
                        let html = `<div class="d-flex justify-content-around">`;
                        if (row.run != null) {
                            html += rut_format(row.run);
                        } else {
                            html += `<span class="text-secondary">S/I</span>`;
                        }
                        html += `</div>`
                        return html;
                    }
                },
                {
                    targets: -2,
                    class: '',
                    render: function (data, type, row) {
                        let html = `<div class="d-flex justify-content-around">`;
                        if (row.email != null) {
                            html += format_emails(row.email);
                        } else {
                            html += `<span class="text-secondary">S/I</span>`;
                        }
                        html += `</div>`
                        return html;
                    }
                },
            ],
            "language": {
                "sProcessing": "Procesando...",
                "sLengthMenu": "Mostrar _MENU_ registros",
                "sZeroRecords": "No se encontraron resultados",
                "sEmptyTable": "No existen profesionales registrados",
                "sInfo": "Mostrando _TOTAL_ registros",
                "sInfoEmpty": "",
                "sInfoFiltered": "(filtrado de un total de _MAX_ registros)",
                "sInfoPostFix": "",
                "sSearch": "Buscador:",
                "sUrl": "",
                "sInfoThousands": ",",
                "sLoadingRecords": "Cargando...",
            }
        });
    },

    spinner: () => {
        const $div = document.getElementById('div_institucion')
        $div.innerHTML = ""
        let $div_load = document.createElement('div_spinner_inst');
        $div_load.setAttribute('id', 'load_tribunal')
        $div_load.setAttribute('class', 'd-flex justify-content-center align-items-center  bg-secondary')
        $div_load.setAttribute('style', 'min-height: 300px;')

        $div_load.innerHTML =
            '       <div class="spinner-grow text-info m-10 opacity-0" role="status"></div>\n' +
            '       <span class="text-info"> Cargando...</span>'

        $div.appendChild($div_load);
    },
}


if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            searchInstitucion.initialize();
        }
    });
} else {
    searchInstitucion.initialize();
}