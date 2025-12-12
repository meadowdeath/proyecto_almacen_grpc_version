// Archivo de inicialización para la base de datos CETI_ALMACEN

// Aquí puedes agregar la lógica para crear colecciones, índices, etc.
db = db.getSiblingDB('CETI_ALMACEN');

db.createCollection("usuarios");

db.usuarios.insertMany([
  {
    nombre: "Juan",
    apellidos: "Pérez López",
    tipo: "Alumno",
    nivel: "Ingeniero",
    registro: "A01234567",
    correo: "juan.perez@ceti.mx",
    grado: 5,
    grupo: "B",
    deudor: false,
    fecha_registro: new Date()
  },
  {
    nombre: "María",
    apellidos: "García Hernández",
    tipo: "Maestro",
    correo: "maria.garcia@ceti.mx",
    deudor: true,
    fecha_registro: new Date()
  },
  {
    nombre: "Carlos",
    apellidos: "Ramírez Torres",
    tipo: "Almacenista",
    deudor: false,
    fecha_registro: new Date()
  }
]);