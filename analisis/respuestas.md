1. Breakpoint y valores observados
Ubicación del breakpoint: En la línea condicional dentro de Articulo.vender(self, cantidad): if cantidad > 0 and cantidad >= self._stock:.

Valores observados en el panel de variables: Al ejecutar articulo.vender(5) sobre Articulo('Sensor', 3), se observó cantidad = 5 y self._stock = 3 (y al probar con stock agotado, _stock = 0 frente a una venta solicitada, por ejemplo cantidad = 1). Al avanzar un paso dentro del bloque if, se veía cómo self._stock pasaba a un valor negativo (3 - 5 = -2, o 0 - 1 = -1).

2. Condición defectuosa y causa del stock negativo
Condición defectuosa: if cantidad > 0 and cantidad >= self._stock:.

Por qué permitía stock negativo: El operador >= exige que la cantidad pedida sea mayor o igual al stock disponible en lugar de menor o igual (<=). Cuando cantidad supera a _stock (por ejemplo, pedir 5 teniendo 3, o pedir 1 teniendo 0), la condición evalúa True, entra en self._stock -= cantidad y resta más unidades de las que existen, dejando _stock por debajo de 0.

3. Comprobación de la corrección y caso límite
Cómo se comprobó: Se probó la versión corregida (cantidad > 0 and cantidad <= self._stock) con tres escenarios:

Venta mayor al stock (vender(5) con stock 3): devuelve False y mantiene _stock en 3.

Caso límite — vender exactamente el stock (vender(3) con stock 3): 3 <= 3 es True, descuenta las 3 unidades, deja _stock en 0 y devuelve True.

Sin stock disponible (vender(1) con stock 0): 1 <= 0 es False, rechaza la venta devolviendo False y conserva _stock en 0.

4. Ejemplo de prueba pytest que falló, significado y resolución
Ejemplo de fallo: Al redactar o ejecutar pruebas de pytest sobre Pedido o Biblioteca (por ejemplo, verificar pedido.calcular_total() == 9.50 o pytest.raises(TypeError) al pasar un objeto que no es Producto), una prueba falla cuando la salida real no coincide con el assert o cuando no se lanza la excepción esperada (por ejemplo, si agregar_producto no validara isinstance(producto, Producto) y aceptara un str o int).

Qué significa: En pytest, un fallo (FAILED) indica que la implementación actual no cumple el comportamiento esperado en ese caso de prueba (ya sea por un error de lógica, un tipo de dato no validado o un valor distinto al esperado).

Cómo se resolvió: Se revisó el mensaje de fallo de pytest (qué assert falló y qué valores o excepciones ocurrieron), se corrigió la validación o el cálculo en la clase correspondiente (producto.py, pedido.py o biblioteca.py) y se volvió a ejecutar pytest hasta que todas las pruebas pasaron.

5. from producto import Producto y carpeta de ejecución
Qué hace from producto import Producto: Importa únicamente la clase Producto definida dentro del módulo producto.py hacia el espacio de nombres del archivo actual (como pedido.py, main.py o test_pedido.py), permitiendo instanciar Producto(...) o comprobar isinstance(x, Producto) sin escribir producto.Producto.

Carpeta de ejecución: Se ejecuta desde la carpeta raíz del proyecto (el mismo directorio que contiene producto.py, pedido.py, main.py y test_pedido.py), para que Python resuelva las importaciones locales entre módulos sin ModuleNotFoundError.