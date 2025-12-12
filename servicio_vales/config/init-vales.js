// Archivo de inicialización para la base de datos CETI_ALMACEN

db = db.getSiblingDB('CETI_ALMACEN');

db.createCollection("vales");

db.vales.insertMany([
  {
    identificador_vale: "VALE001",
    fecha_prestamo: new Date("2025-10-20T09:00:00Z"),
    hora_salida: "09:30",
    hora_regreso: "12:30",
    materiales: [
      { nombre: "Desarmador", cantidad: 3, numerado: false },
      { nombre: "Osciloscopio", cantidad: 1, numerado: true, numeros_serie: ["SN12345"] }
    ],
    alumno: {
      nombre: "Luis Hernández",
      carrera: "Ingeniería Electrónica",
      registro: "A01234567",
      grado: 5,
      grupo: "B"
    },
    profesor: "Dr. Juan Pérez"
  },
  {
    identificador_vale: "VALE002",
    fecha_prestamo: new Date("2025-10-22T14:00:00Z"),
    hora_salida: "14:15",
    hora_regreso: "16:00",
    materiales: [
      { nombre: "Multímetro", cantidad: 2, numerado: false }
    ],
    alumno: {
      nombre: "Ana López",
      carrera: "Tecnología en Mecatrónica",
      registro: "A09876543",
      grado: 3,
      grupo: "A"
    },
    profesor: "Mtro. Carlos Ramírez"
  }
]);