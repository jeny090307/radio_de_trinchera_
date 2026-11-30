-- Radio de Trinchera: base de datos SQLite
CREATE TABLE IF NOT EXISTS leyes (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    autor TEXT,
    anio INTEGER,
    formula TEXT
);
CREATE TABLE IF NOT EXISTS materiales (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    funcion TEXT
);
CREATE TABLE IF NOT EXISTS pruebas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    antena_m REAL NOT NULL,
    vueltas_bobina INTEGER NOT NULL,
    estacion TEXT,
    frecuencia_khz REAL,
    se_escucho INTEGER NOT NULL DEFAULT 0,
    intensidad INTEGER DEFAULT 3,
    fecha TEXT DEFAULT (datetime('now'))
);
INSERT OR IGNORE INTO leyes (id, nombre, autor, anio, formula) VALUES
(1, 'Ley de Ohm', 'Georg Simon Ohm', 1827, 'V = I * R'),
(2, 'Leyes de Kirchhoff', 'Gustav Kirchhoff', 1845, 'KCL y KVL'),
(3, 'Ley de Faraday', 'Michael Faraday', 1831, 'ε = -N * ΔΦ / Δt'),
(4, 'Ley de Lenz', 'Heinrich Lenz', 1834, 'La corriente inducida se opone al cambio'),
(5, 'Leyes de Maxwell', 'James Clerk Maxwell', 1865, 'Cuatro ecuaciones del electromagnetismo'),
(6, 'Ley de Ampère y ley de Biot-Savart', 'André-Marie Ampère', 1820, 'El campo magnético lo produce una corriente'),
(7, 'Ley de Coulomb', 'Charles-Augustin de Coulomb', 1785, 'F = k * q1 * q2 / r²'),
(8, 'Conservación de la energía', NULL, NULL, 'P = V * I');
INSERT OR IGNORE INTO materiales (id, nombre, funcion) VALUES
(1, 'Base de madera', 'Sostiene y ordena los componentes'),
(2, 'Tubo de cartón o plástico', 'Soporte de la bobina'),
(3, 'Alambre de cobre esmaltado', 'Bobina de unas 120 vueltas'),
(4, 'Cuchilla de afeitar oxidada', 'Detector, como el cristal de la radio de galena'),
(5, 'Lápiz y seguro', 'Mina de grafito como bigote de gato'),
(6, 'Cable de cobre para la antena', 'Antena de 15 a 30 metros'),
(7, 'Varilla metálica', 'Toma de tierra'),
(8, 'Auriculares de alta impedancia', 'Unos 2000 ohm, convierten la señal en sonido'),
(9, 'Chinchetas, cable fino y cinta aislante', 'Sujeción y conexiones');
