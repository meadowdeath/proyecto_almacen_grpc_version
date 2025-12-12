// Archivo de inicialización para la base de datos CETI_ALMACEN

// Aquí puedes agregar la lógica para crear colecciones, índices, etc.
db = db.getSiblingDB('CETI_ALMACEN');

db.createCollection("inventario");

db.inventario.insertMany([
  {
    nombre: "Llave inglesa",
    categoria: "Herramientas",
    descripcion: "Llave inglesa ajustable de 12 pulgadas",
    cantidad: 20,
    unidad: "pieza",
    numerado: false,
    ubicacion: "Estante C2",
    valor_aproximado_unitario: 150.00,
    estado: "Disponible",
    fecha_actualizacion: new Date()
  },
  {
    nombre: "Generador de funciones",
    categoria: "Instrumentación",
    descripcion: "Generador de funciones de 10 MHz",
    cantidad: 3,
    unidad: "pieza",
    numerado: true,
    numeros_serie: ["GF12345", "GF12346", "GF12347"],
    ubicacion: "Estante A1",
    valor_aproximado_unitario: 2500.00,
    estado: "Disponible",
    fecha_actualizacion: new Date()
  }
]);