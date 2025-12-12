// Archivo de inicialización para la base de datos CETI_ALMACEN

db = db.getSiblingDB('CETI_ALMACEN');

db.createCollection("reportes");

db.reportes.insertMany([
  {
    identificador_reporte: "RPT-001",
    fecha_adeudo: new Date("2025-10-01T10:00:00Z"),
    deudores: [
      { registro: "A01234567", nombre: "Juan Pérez" },
      { registro: "A09876543", nombre: "Ana López" }
    ],
    materiales: [
      { nombre: "Osciloscopio", cantidad: 1 },
      { nombre: "Fuente de poder", cantidad: 1 }
    ],
    penalizacion: [
      { nombre: "Puntas BNC", cantidad: 2 }
    ],
    tiempo_transcurrido_dias: 24
  },
  {
    identificador_reporte: "RPT-002",
    fecha_adeudo: new Date("2025-09-15T15:30:00Z"),
    deudores: [
      { registro: "A01122334", nombre: "Carlos Ramírez" }
    ],
    materiales: [
      { nombre: "Multímetro", cantidad: 2 }
    ],
    penalizacion: [
      { nombre: "Pilas AA", cantidad: 4 }
    ],
    tiempo_transcurrido_dias: 40
  }
]);