// Las ocho fases del caso del hotel. `inicio` y `meses` son una estimación provisional.
interface Ficha { nombre: string; objetivo: string; tecnica: string; entregable: string; perfiles: string }
export const totalMeses = 16;
export const fases: { inicio: number; meses: number; es: Ficha; en: Ficha }[] = [
  { inicio: 1, meses: 2,
    es: { nombre: 'Diagnóstico patrimonial', objetivo: 'Saber qué es el edificio, qué guarda y qué está protegido.', tecnica: 'Archivo, normativa y visita de inspección.', entregable: 'Informe de protección e inventario preliminar.', perfiles: 'Historia del arte, derecho del patrimonio, ingeniería.' },
    en: { nombre: 'Heritage assessment', objetivo: 'Find out what the building is, what it holds and what is protected.', tecnica: 'Archives, regulations and an inspection visit.', entregable: 'Protection report and first inventory.', perfiles: 'Art history, heritage law, engineering.' } },
  { inicio: 2, meses: 3,
    es: { nombre: 'Levantamiento digital', objetivo: 'Tener una copia exacta del edificio antes de tocarlo.', tecnica: 'Escáner láser, fotogrametría y dron.', entregable: 'Nube de puntos y modelos 3D de las piezas.', perfiles: 'Topografía, ingeniería, pilotaje de dron.' },
    en: { nombre: 'Digital survey', objetivo: 'Keep an exact copy of the building before touching it.', tecnica: 'Laser scanning, photogrammetry and drone.', entregable: 'Point cloud and 3D models of the pieces.', perfiles: 'Surveying, engineering, drone piloting.' } },
  { inicio: 3, meses: 3,
    es: { nombre: 'Análisis técnico oculto', objetivo: 'Descubrir lo que no se ve en muros y pinturas.', tecnica: 'Termografía, mapa de humedades, infrarrojo y rayos X.', entregable: 'Mapa de patologías y hallazgos.', perfiles: 'Conservación, física aplicada, ingeniería.' },
    en: { nombre: 'Hidden technical analysis', objetivo: 'Discover what walls and paintings hide.', tecnica: 'Thermography, damp mapping, infrared and X-ray.', entregable: 'Map of damage and findings.', perfiles: 'Conservation, applied physics, engineering.' } },
  { inicio: 4, meses: 4,
    es: { nombre: 'HBIM y gestión de activos', objetivo: 'Unir el edificio y su colección en un mismo modelo.', tecnica: 'Modelo HBIM con cada pieza vinculada a su sala.', entregable: 'Modelo con el estado y el plan de conservación de cada pieza.', perfiles: 'BIM, gestión de activos, conservación.' },
    en: { nombre: 'HBIM and asset management', objetivo: 'Bring the building and its collection into one model.', tecnica: 'HBIM model with each piece linked to its room.', entregable: 'Model with the condition and care plan of each piece.', perfiles: 'BIM, asset management, conservation.' } },
  { inicio: 6, meses: 5,
    es: { nombre: 'Diseño compatible', objetivo: 'Decidir qué se puede tocar y por dónde van las instalaciones.', tecnica: 'Estudio de alternativas sobre el modelo.', entregable: 'Proyecto de intervención.', perfiles: 'Arquitectura, instalaciones, conservación.' },
    en: { nombre: 'Compatible design', objetivo: 'Decide what can be touched and where services run.', tecnica: 'Design options tested on the model.', entregable: 'Intervention project.', perfiles: 'Architecture, building services, conservation.' } },
  { inicio: 9, meses: 5,
    es: { nombre: 'Gemelo digital y conservación preventiva', objetivo: 'Detectar un problema antes de que dañe una pieza.', tecnica: 'Sensores de temperatura, humedad y luz.', entregable: 'Panel de control con alertas.', perfiles: 'IoT, datos, conservación preventiva.' },
    en: { nombre: 'Digital twin and preventive care', objetivo: 'Spot a problem before it harms a piece.', tecnica: 'Temperature, humidity and light sensors.', entregable: 'Dashboard with alerts.', perfiles: 'IoT, data, preventive conservation.' } },
  { inicio: 9, meses: 7,
    es: { nombre: 'Experiencia del huésped', objetivo: 'Que la historia del edificio forme parte de la estancia.', tecnica: 'Relato, realidad aumentada, sala inmersiva y réplicas táctiles.', entregable: 'Aplicación, sala y réplicas.', perfiles: 'Diseño, museografía, desarrollo.' },
    en: { nombre: 'Guest experience', objetivo: 'Make the history of the building part of the stay.', tecnica: 'Storytelling, augmented reality, immersive room and tactile replicas.', entregable: 'App, room and replicas.', perfiles: 'Design, exhibition design, development.' } },
  { inicio: 15, meses: 2,
    es: { nombre: 'Operación y traspaso', objetivo: 'Que el hotel sepa cuidar lo que tiene.', tecnica: 'Formación y pruebas con el personal.', entregable: 'Plan de mantenimiento y manuales.', perfiles: 'Gestión de activos, formación.' },
    en: { nombre: 'Operation and handover', objetivo: 'Make sure the hotel can look after what it has.', tecnica: 'Training and trials with staff.', entregable: 'Maintenance plan and manuals.', perfiles: 'Asset management, training.' } },
];
