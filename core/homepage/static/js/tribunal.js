const selectTribunal = {
    initialize: () => {

        $('#id_comunas').select2({
            theme: "bootstrap-5",
            placeholder : "Escriba nombre de comuna para filtrar",
        }).on("select2:select", function (e) {
            let selected_element = $(e.currentTarget);
            let select_val = selected_element.val();
            if (select_val != '') {
                $('#div_comunas, #div_tribunal').css ('display','none')
                selectTribunal.spinner()
                let sel = $('#id_comunas :selected').text();
                $('#hdn_comuna').val(sel);
                selectTribunal.buscarTribunal(sel)
            }


        });

        //document.getElementById('id_comuna').addEventListener('change', () => {
        //    alert("hola")
        //});
        document.getElementById('id_comunas').addEventListener('change', () => {
            alert("mdkc");
        });

    },
    buscarTribunal: (sel_comuna) => {
        tribunal_dict.forEach((element) => {
            if (element.comunas.indexOf(sel_comuna) !== -1) {
                selectTribunal.drawTribunal(element, sel_comuna);
            }
        });
    },
    drawTribunal: (selTribunal, sel_comuna) => {
        const $divLoad = document.querySelector('#load_tribunal')
        const $divTribunal = document.querySelector('#div_tribunal')
        const $nombre = document.querySelector('#nombre_tribunal')
        const $comunas = document.querySelector('#div_comunas')

        setTimeout(function () {
            $nombre.innerHTML = selTribunal.name
            selectTribunal.drawUl(selTribunal.comunas, sel_comuna)
            $divLoad.remove();
            $divTribunal.style.display = 'block'
            $nombre.style.display = 'block'
            $comunas.style.display = 'block'
        }, 500);


    },
    drawUl: (comunas) => {
        const $comunas = document.querySelector('#div_comunas');
        $comunas.innerHTML = ""

        const crearItem = (elemento) => {
            let sel = document.querySelector('#hdn_comuna').value
            classValue = sel.toLowerCase().trim() === elemento.toLowerCase().trim()? 'list-group-item active': 'list-group-item';
            let li = document.createElement('li');
            li.setAttribute('class', classValue)
            li.textContent = elemento;
            return li;
        };

        const crearLista = (elementos) => {
            let ul = document.createElement('ul');
            ul.setAttribute('class', 'list-group list-group-horizontal d-flex justify-content-center')

            elementos.forEach((ele) =>{
                //let li_item = crearItem(ele)
                //console.log(ele)
                 ul.appendChild(crearItem(ele))
            })

            return ul
        };

        comunas = comunas.split('-');
        comunasArrArr = []
        cant_ele = 5
        for(let i= 0 ; i < comunas.length; i+= cant_ele){
            let ul = comunas.slice(i, i + cant_ele);
            comunasArrArr.push(ul)
        }
        comunasArrArr.forEach((arr) => {
            $comunas.appendChild(crearLista(arr))
        })


    },

    spinner: () => {
        const $div = document.getElementById('div_load')
        $div.innerHTML = ""
        let $div_load = document.createElement('div');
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
            selectTribunal.initialize();
        }
    });
} else {
    selectTribunal.initialize();
}