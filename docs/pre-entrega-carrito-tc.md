# Casos de prueba del carrito de compras

---

## Añadir un producto al carrito haciendo clic en el botón correspondiente

precondiciones:
- usuario autenticado en SauceDemo con credenciales válidas
- navegador situado en la página del catálogo (`/inventory.html`)
- el carrito se encuentra vacío (sin productos añadidos previamente)

datos de prueba (primer producto):
- nombre: "Sauce Labs Backpack"
- selector botón agregar: `[data-test="add-to-cart-sauce-labs-backpack"]`

pasos:
- esperar a que el contenedor del catálogo (`#inventory_container`) sea visible
- obtener el primer producto visible (`.inventory_item` en índice `0`)
- obtener el botón "Add to cart" (`[data-test="add-to-cart-sauce-labs-backpack"]`)
- hacer click en el botón "Add to cart"
- verificar que el botón del producto cambie su texto a "Remove" y su selector a `[data-test="remove-sauce-labs-backpack"]`

---

## Verificar que el contador del carrito se incremente correctamente

precondiciones:
- usuario autenticado en SauceDemo con credenciales válidas
- navegador situado en la página del catálogo (`/inventory.html`)
- el carrito se encuentra vacío antes de la acción

datos de prueba esperados:
- producto a añadir: "Sauce Labs Backpack"
- valor esperado del contador: "1"

pasos:
- esperar a que el contenedor del catálogo (`#inventory_container`) sea visible
- hacer click en el botón `[data-test="add-to-cart-sauce-labs-backpack"]` del primer producto
- esperar a que aparezca el badge contador del carrito (`[data-test="shopping-cart-badge"]`)
- verificar que el badge contador esté visible y su texto sea "1"

---

## Navegar al carrito de compras

precondiciones:
- usuario autenticado en SauceDemo con credenciales válidas
- navegador situado en la página del catálogo (`/inventory.html`)
- al menos un producto añadido al carrito

pasos:
- obtener el enlace del ícono del carrito (`[data-test="shopping-cart-link"]`)
- hacer click en el ícono del carrito
- esperar a que el contenedor del carrito (`[data-test="cart-contents-container"]`) sea visible
- verificar redirección a la URL `"/cart.html"`
- verificar que el título de la página (`[data-test="title"]`) sea "Your Cart"

---

## Comprobar que el producto añadido aparezca correctamente en el carrito

precondiciones:
- usuario autenticado en SauceDemo con credenciales válidas
- primer producto ("Sauce Labs Backpack") añadido al carrito
- navegador situado en la página del carrito (`/cart.html`)

datos de prueba esperados (primer producto):
- cantidad: "1"
- nombre: "Sauce Labs Backpack"
- precio: "$29.99"

pasos:
- esperar a que la lista del carrito (`[data-test="cart-list"]`) sea visible
- obtener la lista de elementos dentro del carrito usando el selector `.cart_item`
- verificar que la cantidad de ítems en el carrito sea igual a `1`
- capturar el primer ítem de la lista (índice `0`)
- verificar que la cantidad del ítem (`[data-test="item-quantity"]`) sea "1"
- verificar que el nombre del ítem (`[data-test="inventory-item-name"]`) sea "Sauce Labs Backpack"
- verificar que el precio del ítem (`[data-test="inventory-item-price"]`) sea "$29.99"
