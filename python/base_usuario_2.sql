-- Crear 3 usuarios
SELECT * FROM usuarios;
INSERT INTO usuarios (id, nombre, apellido, email, created_at, updated_at)
VALUES(1, 'catalina', 'caripan', 'rata_72@gmail.com', '2026-09-07 00:00:05', '2026-09-07 00:00:20');
SELECT * FROM usuarios;-- insertar usuario en la tabla usuarios--

SELECT * FROM usuarios;
INSERT INTO usuarios (id, nombre, apellido, email, created_at, updated_at)
VALUES(2,'pepe', 'gonzales', 'pepe12@gmail.com', now(), now());
SELECT * FROM usuarios;

SELECT * FROM usuarios;
INSERT INTO usuarios (id, nombre, apellido, email, created_at, updated_at)
VALUES(3,'betty', 'pinzon', 'zolano12@gmail.com', now(), now());
SELECT * FROM usuarios;

-- Recupera todos los usuarios
SELECT * FROM usuarios;

-- Recupera el primer usuario utilizando la columna de email como condicional
SELECT * FROM usuarios
WHERE email=  'rata_72@gmail.com';
SELECT * FROM usuarios;


-- Recupera el último usuario utilizando la columna id como condicional
SELECT * FROM usuarios
WHERE id=  3;
SELECT * FROM usuarios;


-- Cambia el usuario con id 2 para que su nombre sea “Miu”
select * from usuarios;
UPDATE usuarios
SET nombre = 'miu'
WHERE id = 2;
SELECT *
from usuarios;


-- Elimina el usuario con id 3 de la tabla
SELECT * FROM usuarios;
DELETE FROM usuarios WHERE id = 3;
select *
FROM usuarios;


-- Obtén todos los usuarios, ordenados por su apellido
SELECT * FROM usuarios
ORDER BY apellido asc;
select *
FROM usuarios;

-- Obtén todos los usuarios ordenados por su nombre de manera descendente
SELECT * FROM usuarios
ORDER BY nombre  DESC;
SELECT *
FROM usuarios;