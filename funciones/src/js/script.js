/* funciones

*/
function funcionDeclarativa(){
let valor_hora = prompt(" ingrese un valor de hora")
const CANTIDAD_HORAS = 44
let salario = valor_hora * CANTIDAD_HORAS
console.log(salario)
}

funcionDeclarativa()


let funcionDeExpresion = function() {
let valor_hora = prompt(" ingrese un valor de hora")
const CANTIDAD_HORAS = 44
let salario = valor_hora * CANTIDAD_HORAS
console.log(salario)
}

funcionDeclarativa()


let funcionFlecha = () => {
let valor_hora = prompt(" ingrese un valor de hora")
const CANTIDAD_HORAS = 44
let salario = valor_hora * CANTIDAD_HORAS
console.log(salario)
}

funcionDeclarativa()