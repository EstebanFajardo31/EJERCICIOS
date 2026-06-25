let mayor = 0;
let x;

do {

    x = Number(prompt("Ingrese un número (negativo para terminar):"));

    if (x > mayor) {
        mayor = x;
    }

} while (x >= 0);

document.write("El número mayor es: " + mayor);