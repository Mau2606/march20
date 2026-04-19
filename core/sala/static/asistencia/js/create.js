const formCertificado = {
    initialize: () => {
        formCertificado.otroChange()

        document.getElementById('id_presentado').addEventListener('change', (e) => {
            let mostrar = e.target.value == 3 ? 'block' : 'none';
            formCertificado.otroChange(mostrar);
        })

        document.getElementById('id_run_certificado').addEventListener('keyup', (e) => {
            e.target.value = e.target.value.toUpperCase().trim();
        });

        document.getElementById('id_nombres_certificado').addEventListener('keyup', (e) => {
            e.target.value = e.target.value.toUpperCase().trim();
        });

        document.getElementById('id_rit_certificado').addEventListener('keyup', (e) => {
            e.target.value = e.target.value.toUpperCase().trim();
        });

         document.getElementById('id_otro').addEventListener('keyup', (e) => {
            e.target.value = e.target.value.toUpperCase().trim();
        });
    },
    otroChange: (mostrar = 'none') => {
        document.getElementById('id_otro').value = mostrar == 'block' ? '' : 'otro';
        document.getElementById('divOtro').style.display = mostrar;
    },

    tabla: () =>{

    }

}


if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            formCertificado.initialize();
        }
    });
} else {
    formCertificado.initialize();
}