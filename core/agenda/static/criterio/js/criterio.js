const criterioAdd = {
    initialize: () => {


    },
}


if (document.readyState === 'loading') {

    document.addEventListener('readystatechange', (event) => {
        if (event.target.readyState === 'interactive') {
            criterioAdd.initialize();
        }
    });
} else {
    criterioAdd.initialize();
}