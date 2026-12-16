# app.py - AURA STORE - Catálogo Negro y Dorado de Lujo
# WhatsApp: 313 767 5679

from flask import Flask, render_template_string
import urllib.parse

app = Flask(__name__)

WHATSAPP = "573137675679"
NUMERO_VISIBLE = "313 767 5679"

# ============ PRODUCTOS AL DETAL ============
PRODUCTOS = [
    {
        "nombre": "Relojeria",
        "precio": 249000,
        "categoria": "Relojes",
        "img": "https://unsplash.com",
    },
    {
        "nombre": "Anillos",
        "precio": 159000,
        "categoria": "Anillos",
        "img": "/static/anillo.jpeg",
    },
    {
        "nombre": "Billeteras",
        "precio": 75000,
        "categoria": "Billeteras",
        "img": "/static/billetera.jpeg",
    },
    {
          "nombre": "Conjuntos", 
          "precio": 280000, 
          "categoria": "Conjuntos", 
          "img": "/static/conjunto.jpeg",
    },
    {
        "nombre": "Dijes",
        "precio": 65000,
        "categoria": "Dijes",
        "img": "/static/dije.jpeg"
    },
    {
        "nombre": "Cadenas",
        "precio": 145000,
        "categoria": "Cadenas",
        "img": "/static/collar.jpeg"
    },
    {
        "nombre": "Candongas",
        "precio": 55000,
        "categoria": "Candongas",
        "img": "/static/candongas.jpeg"
    },
    {
        "nombre": "Aretes Largos",
        "precio": 60000,
        "categoria": "Aretes",
        "img": "/static/aretes.jpeg"
    },
    {
        "nombre": "Topos",
        "precio": 45000,
        "categoria": "Topos",
        "img": "/static/topos.jpeg"
    },
    {
        "nombre": "Pulseras",
        "precio": 95000,
        "categoria": "Pulseras",
        "img": "/static/pulsera.jpeg"
    },
    {
        "nombre": "Herrajes",
        "precio": 50000,
        "categoria": "Herrajes",
        "img": "/static/herraje.jpeg"
    },
    {
        "nombre": "Tobilleras",
        "precio": 68000,
        "categoria": "Tobilleras",
        "img": "/static/tobillera.jpeg"
    },
    {
        "nombre": "Gorras",
        "precio": 65000,
        "categoria": "Gorras",
        "img": "/static/gorra.jpeg"
    },
    {
        "nombre": "Camisetas Premium",
        "precio": 85000,
        "categoria": "Camisetas",
        "img": "/static/camiseta.jpeg"
    },
    {
        "nombre": "Lentes de Sol UV400",
        "precio": 95000,
        "categoria": "Lentes de sol",
        "img": "/static/lentes.jpeg"
    },
    {
        "nombre": "Gafas Deportivas Ciclismo/Running",
        "precio": 110000,
        "categoria": "Gafas deportivas",
        "img": "/static/gafas_deportivas.jpeg"
    },
    {
        "nombre": "Zapatillas Urbanas Edición Aura",
        "precio": 220000,
        "categoria": "Zapatillas",
        "img": "/static/zapatillas.jpeg"
    },
    {
        "nombre": "Pack Boxers Microfibra x3",
        "precio": 60000,
        "categoria": "Boxers",
        "img": "/static/boxers.jpeg"
    },
    {
        "nombre": "Playeras",
        "precio": 70000,
        "categoria": "Playeras",
        "img": "/static/playera.jpeg"
    },
    {
        "nombre": "Canguro Riñonera Táctico",
        "precio": 80000,
        "categoria": "Canguros",
        "img": "/static/canguro.jpeg"
    }      
    ]
# ============ 8 SERVICIOS AURA (Cuadrícula inferior) ============
SERVICIOS = [
{
        "corto": "GPS",
        "nombre": "GPS Seguridad Avanzada",        "subtitulo": "PLAN PREMIUM 390.000",
        "descripcion": "incluye GPS • instalación • membresía 1 año",
        "icono": "gps"
    },
    {
        "corto": "Agro",
        "nombre": "Agro Plan Emprendedor",
        "subtitulo": "POLLO DE ENGORDE LINEA COOP 500",
        "descripcion": "",
        "icono": "agro"
    },
    {
        "corto": "Design",
        "nombre": "Design Diseño y Personalización",
        "subtitulo": "Identidad visual a medida",
        "descripcion": "",
        "icono": "design"
    },
    {
        "corto": "Capital",
        "nombre": "Capital Préstamos",
        "subtitulo": "Financiación flexible y rápida",
        "descripcion": "",
        "icono": "capital"
    },
    {
        "corto": "Motor",
        "nombre": "Motor Mecánica Especializada",
        "subtitulo": "Diagnóstico y mantenimiento premium",
        "descripcion": "",
        "icono": "motor"
    },
    {
        "corto": "Marketing",
        "nombre": "Marketing Vende Tu Vehículo Sin Moverte",
        "subtitulo": "Promoción digital y ventas online",
        "descripcion": "",
        "icono": "marketing"
    },
    {
        "corto": "Socio",
        "nombre": "Socio Comercial",
        "subtitulo": "Programa de Activos",
        "descripcion": "",
        "icono": "socio"
    },
    {
        "corto": "Aura Store",
        "nombre": "Aura Store Moda y Alta Joyería",
        "subtitulo": "Piezas exclusivas y elegantes",
        "descripcion": "",
        "icono": "aura"
    }
]
CATEGORIAS = ["Todo"] + list(dict.fromkeys(p["categoria"] for p in PRODUCTOS))
def wa_link(texto):
    return f"https://wa.me/{WHATSAPP}?text={urllib.parse.quote(texto)}"

for p in PRODUCTOS:
    precio_txt = f"{p['precio']:,}".replace(",", ".")
    p["wa"] = wa_link(f"Hola AURA STORE, quiero pedir: {p['nombre']} (${precio_txt}) al detal, ¿está disponible?")
    p["precio_fmt"] = f"${precio_txt}"

for s in SERVICIOS:
    s["wa"] = wa_link(f"Hola AURA STORE, me interesa información sobre el servicio: {s['nombre']}")

WA_GENERAL = wa_link("Hola AURA STORE, quiero hacer una consulta")

HTML = r"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AURA STORE - Catálogo Exclusivo</title>
<link rel="preconnect" href="https://googleapis.com">
<link rel="preconnect" href="https://gstatic.com" crossorigin>
<link href="https://googleapis.com" rel="stylesheet">
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  
  body {
    background-color: #050505;
    color: #ffffff;
    font-family: 'Montserrat', sans-serif;
    display: flex;
    flex-direction: column;
    align-items: center;
  }

  /* Contenedor principal estilo móvil con fondo de mármol oscuro y vetas doradas */
  .container {
    width: 100%;
    max-width: 460px;
    min-height: 100vh;
    background-color: #080808;
    background-image: 
      radial-gradient(ellipse at top, rgba(212, 175, 55, 0.18) 0%, rgba(8, 8, 8, 0.90) 50%),
      url('/static/marmol.jpeg');
    background-size: cover;
    background-position: center top;
    background-attachment: fixed;
    padding: 0 16px 32px;
    box-shadow: 0 0 40px rgba(0,0,0,0.95);
  }

  /* Encabezado con Águila y Tipografía Elegante */
  .header {
    text-align: center;
    padding-top: 26px;
    padding-bottom: 18px;
  }
  .eagle-wrap {
  width: 100%;
  max-width: 390px;
  height: 235px;
  margin: -12px auto 4px;
  display: flex;
  justify-content: center;
  align-items: center;
}
  .brand-title {
  font-family: Georgia, 'Times New Roman', serif;
  font-size: 18px;
  font-weight: 700;
  letter-spacing: 6px;
  text-align: center;
  margin-top: -6px;
  margin-bottom: 18px;
  background: linear-gradient(180deg, #fff3b0 0%, #f5c342 45%, #c88614 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  filter: drop-shadow(0 2px 4px rgba(0, 0, 0, 0.8));
}
  .brand-store {
    font-family: 'Cinzel', serif;
    font-size: 21px;
    letter-spacing: 5px;
    color: #e8d5a7;
    margin-left: 5px;
    margin-top: 4px;
    font-weight: 600;
  }

  /* Barra de Búsqueda */
  .search-box {
    position: relative;
    margin: 6px 0 16px;
  }
  .search-box svg {
    position: absolute;
    left: 16px;
    top: 50%;
    transform: translateY(-50%);
    width: 18px;
    height: 18px;
    stroke: #c5a059;
  }
  .search-box input {
    width: 100%;
    padding: 13px 16px 13px 44px;
    border-radius: 14px;
    border: 1px solid rgba(197, 160, 89, 0.55);
    background: rgba(14, 14, 14, 0.85);
    color: #fff;
    font-size: 14px;
    outline: none;
    transition: border-color 0.2s;
  }
  .search-box input:focus {
    border-color: #e6c678;
  }
  .search-box input::placeholder {
    color: #a89f8d;
  }

  /* Píldoras de Categorías */
  .cats {
    display: flex;
    gap: 9px;
    overflow-x: auto;
    padding-bottom: 6px;
    margin-bottom: 16px;
    scrollbar-width: none;
  }
  .cats::-webkit-scrollbar { display: none; }
  .cats button {
    flex: 0 0 auto;
    background: rgba(15, 15, 15, 0.85);
    border: 1px solid rgba(197, 160, 89, 0.55);
    color: #f0e6d2;
    padding: 8px 18px;
    border-radius: 22px;
    font-size: 13px;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.2s;
  }
  .cats button.active {
    background: linear-gradient(135deg, #e5c372 0%, #b88c38 100%);
    color: #0a0a0a;
    border-color: #f3d78b;
    font-weight: 700;
  }

  /* Títulos de sección */
  .brand-title {
  font-family: Georgia, 'Times New Roman', serif;
  font-size: 16px;
  font-weight: 400;
  color: #e8d5a7;
  letter-spacing: 6px;
  text-align: center;
  margin-top: -6px;
  margin-bottom: 18px;
}

  /* Cuadrícula de Productos */
  .grid-prod {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 13px;
    margin-bottom: 26px;
  }
  .card {
    background: rgba(12, 12, 12, 0.92);
    border: 1px solid rgba(197, 160, 89, 0.55);
    border-radius: 14px;
    padding: 10px 10px 13px;
    text-align: center;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    box-shadow: 0 6px 16px rgba(0,0,0,0.6);
  }
  .card.hidden {
    display: none;
  }
  .card-img-box {
    width: 100%;
    height: 145px;
    background: #050505;
    border-radius: 9px;
    overflow: hidden;
    margin-bottom: 10px;
  }
  .card-img-box img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.3s ease;
  }
  .card:hover .card-img-box img {
    transform: scale(1.05);
  }
  .card h3 {
    font-size: 13.5px;
    font-weight: 500;
    color: #f2ece1;
    line-height: 1.3;
    margin-bottom: 4px;
  }
  .card .precio {
    font-size: 17px;
    font-weight: 700;
    color: #e6c678;
    margin-bottom: 10px;
  }
  .btn-wa {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    background: linear-gradient(180deg, #32a852 0%, #24823d 100%);
    color: #ffffff;
    text-decoration: none;
    padding: 8px 10px;
    border-radius: 9px;
    font-size: 13px;
    font-weight: 600;
    border: 1px solid rgba(255,255,255,0.15);
    transition: opacity 0.2s;
  }
  .btn-wa:hover { opacity: 0.9; }
  .btn-wa svg { width: 15px; height: 15px; fill: #fff; }

  /* Mensaje sin resultados */
  .no-results {
    display: none;
    text-align: center;
    color: #a89f8d;
    padding: 24px 10px;
    font-size: 14px;
  }

  /* Separador con líneas doradas "Nuestros Servicios" */
  .serv-header {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 12px;
    margin-bottom: 16px;
  }
  .serv-header::before, .serv-header::after {
    content: "";
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(197, 160, 89, 0.6), transparent);
  }
  .serv-header h2 {
    font-family: 'Cinzel', serif;
    font-size: 18px;
    color: #f3e5c8;
    font-weight: 600;
    white-space: nowrap;
  }

  /* Cuadrícula de 8 Servicios */
  .grid-serv {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 9px;
    margin-bottom: 24px;
  }
  .serv-item {
    background: rgba(14, 14, 14, 0.88);
    border: 1px solid rgba(197, 160, 89, 0.5);
    border-radius: 12px;
    padding: 13px 4px 11px;
    text-align: center;
    text-decoration: none;
    color: #f2ece1;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 8px;
    transition: transform 0.15s, border-color 0.2s;
  }
  .serv-item:hover {
    transform: translateY(-2px);
    border-color: #e6c678;
  }
  .serv-item svg {
    width: 26px;
    height: 26px;
    stroke: #dfc075;
    fill: none;
    stroke-width: 1.6;
    stroke-linecap: round;
    stroke-linejoin: round;
  }
  .serv-item span {
    font-size: 11px;
    font-weight: 500;
  }

  /* Pie de página / Botón WhatsApp General */
  .footer {
    text-align: center;
    border-top: 1px solid rgba(197, 160, 89, 0.3);
    padding-top: 18px;
  }
.btn-wa-main {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    width: 100%;
    padding: 13px;
    border-radius: 12px;
    background: linear-gradient(135deg, #e5c372 0%, #b88c38 100%);
    color: #0a0a0a;
    font-weight: 700;
    font-size: 14px;
    text-decoration: none;
    margin-bottom: 12px;
    box-shadow: 0 4px 15px rgba(212, 175, 55, 0.25);
  }
  .footer p {
    font-size: 12px;
    color: #8c8270;
  }
   .serv-section { padding: 20px 12px; }
.serv-header h2 {
  text-align: center;
  color: #f3e5ab;
  font-family: Georgia, serif;
  letter-spacing: 2px;
  font-size: 20px;
  margin-bottom: 18px;
}
.grid-serv {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 12px;
}
.serv-card {
  background: rgba(15, 15, 15, 0.9);
  border: 1px solid #c5a059;
  border-radius: 12px;
  padding: 14px 10px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  text-align: center;
  box-shadow: 0 0 10px rgba(197, 160, 89, 0.15);
}
.serv-top {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  margin-bottom: 8px;
}
.serv-icon svg {
  width: 28px;
  height: 28px;
  stroke: #e2c07d;
  stroke-width: 1.6;
  fill: none;
}
.serv-card h3 {
  font-size: 13px;
  color: #ffffff;
  font-weight: 700;
  text-align: left;
  line-height: 1.2;
}
.serv-sub {
  font-size: 11px;
  font-weight: 600;
  color: #e2e2e2;
  margin-bottom: 4px;
}
.serv-desc {
  font-size: 9px;
  color: #b0b0b0;
  margin-bottom: 10px;
}
.btn-serv-wa {
  margin-top: auto;
  background: linear-gradient(180deg, #439a46 0%, #2d6a30 100%);
  color: #ffffff;
  text-decoration: none;
  font-size: 10.5px;
  font-weight: 600;
  padding: 7px 6px;
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 5px;
}
.serv-footer {
  text-align: center;
  font-size: 11px;
  color: #d4af37;
  margin-top: 18px;
  letter-spacing: 0.5px;
}
/* Cinta animada superior */
.top-marquee {
  width: 100%;
  overflow: hidden;
  background: rgba(10, 10, 10, 0.92);
  border-bottom: 1px solid rgba(197, 160, 89, 0.35);
  padding: 8px 0;
  white-space: nowrap;
}
.marquee-track {
  display: inline-block;
  animation: scrollMarquee 18s linear infinite;
}
.marquee-track span {
  font-size: 11px;
  font-weight: 500;
  letter-spacing: 2px;
  color: #e8d5a7;
}
@keyframes scrollMarquee {
  0% { transform: translateX(0); }
  100% { transform: translateX(-50%); }
}

/* Tarjetas informativas superiores */
.info-cards {
  display: flex;
  flex-direction: column;
  gap: 10px;
  padding: 0 12px 16px;
}
.info-card {
  background: rgba(15, 15, 15, 0.78);
  border: 1px solid rgba(197, 160, 89, 0.35);
  border-radius: 10px;
  padding: 12px 14px;
  text-align: left;
}
.info-label {
  font-size: 10px;
  font-weight: 600;
  letter-spacing: 1.8px;
  color: #d4af37;
  margin-bottom: 4px;
  text-transform: uppercase;
}
.info-text {
  font-size: 12.5px;
  color: #e2e2e2;
  line-height: 1.4;
}
/* Botón Agregar al pedido en tarjeta */
.btn-add-cart {
  width: 100%;
  margin-top: 8px;
  background: linear-gradient(180deg, #f3d078 0%, #d4af37 100%);
  color: #111111;
  border: none;
  border-radius: 20px;
  padding: 8px 10px;
  font-size: 12px;
  font-weight: 700;
  cursor: pointer;
}
.btn-add-cart:active { transform: scale(0.97); }

/* Barra flotante inferior */
.cart-bar {
      position: fixed !important;
      bottom: 16px !important;
      left: 50% !important;
      transform: translateX(-50%) !important;
      width: 92%;
      max-width: 430px;
      background: #0e0e0e;
      border: 1.5px solid #d4af37;
      border-radius: 16px;
      padding: 12px 14px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      box-shadow: 0 8px 25px rgba(0, 0, 0, 0.95);
      z-index: 99999 !important;
    }
}
.cart-label { font-size: 9.5px; letter-spacing: 1.5px; color: #d4af37; font-weight: 700; }
.cart-summary { font-size: 13.5px; font-weight: 700; color: #ffffff; margin-top: 2px; }
.cart-actions { display: flex; gap: 8px; align-items: center; }
.btn-cart-ver {
  background: transparent;
  border: 1px solid rgba(212, 175, 55, 0.6);
  color: #f3e5ab;
  padding: 8px 14px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
}
.btn-cart-enviar {
  background: #25d366;
  color: #0b1a10;
  border: none;
  padding: 8px 14px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 700;
  display: flex;
  align-items: center;
  gap: 5px;
  cursor: pointer;
}
.btn-cart-enviar.full { width: 100%; justify-content: center; padding: 11px; font-size: 13.5px; }

/* Modal Ver Pedido */
.cart-modal {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.82);
  display: flex;
  justify-content: center;
  align-items: flex-end;
  z-index: 1000;
}
.cart-modal-box {
  width: 100%;
  max-width: 460px;
  background: #121212;
  border-top: 1px solid #d4af37;
  border-radius: 20px 20px 0 0;
  padding: 18px 18px 95px;
  max-height: 82vh;
  display: flex;
  flex-direction: column;
}
.cart-modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid rgba(255,255,255,0.1);
  padding-bottom: 10px;
}
.cart-modal-header h3 { color: #f3e5ab; font-size: 16px; margin: 0; }
.btn-close-modal { background: none; border: none; color: #fff; font-size: 18px; cursor: pointer; }
.cart-items-list { overflow-y: auto; margin: 12px 0; display: flex; flex-direction: column; gap: 10px; }
.cart-item-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: rgba(255,255,255,0.04);
  padding: 10px;
  border-radius: 10px;
}
.cart-item-name { font-size: 13px; font-weight: 600; color: #fff; }
.cart-item-price { font-size: 11.5px; color: #d4af37; }
.cart-qty-controls { display: flex; align-items: center; gap: 8px; }
.btn-qty {
  width: 26px; height: 26px; border-radius: 50%; border: 1px solid #d4af37;
  background: transparent; color: #fff; font-weight: bold; cursor: pointer;
}
.cart-modal-total { font-size: 15px; font-weight: 700; color: #f3e5ab; margin-bottom: 10px; text-align: right; }
.top-marquee {
    width: 100%;
    overflow: hidden;
    white-space: nowrap;
    padding: 10px 0;
  }

  .marquee {
    display: inline-flex;
    animation: desplazar 18s linear infinite;
  }

  .marquee span {
    display: inline-block;
    padding-right: 20px;
  }

  @keyframes desplazar {
    0% { transform: translateX(0); }
    100% { transform: translateX(-50%); }
  }
  .top-marquee {
    width: 100%;
    max-width: 100%;
    overflow: hidden;
    white-space: nowrap;
    box-sizing: border-box;
  }

  .container {
    overflow-x: hidden;
  }
  .top-marquee {
    position: relative;
    width: 100%;
    overflow: hidden;
  }

  .marquee {
    display: flex;
    width: max-content;
    animation: desplazar 18s linear infinite;
  }

  .container * {
    max-width: 100%;
    box-sizing: border-box;
  }
  .marquee, .marquee span {
    max-width: none !important;
    white-space: nowrap !important;
    flex-shrink: 0;
  }
  .container {
    padding: 0 16px;
    box-sizing: border-box;
  }

  .container > div {
    width: 100%;
    max-width: 100%;
    box-sizing: border-box;
  }
  [class*="grid"], [class*="catalog"], [class*="products"] {
    display: grid !important;
    grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
    gap: 12px !important;
    width: 100% !important;
    max-width: 100% !important;
    box-sizing: border-box !important;
  }

  [class*="card"] {
    width: 100% !important;
    min-width: 0 !important;
    max-width: 100% !important;
    box-sizing: border-box !important;
  }
  /* Ajuste universal para evitar que textos largos se salgan de las tarjetas */
  [class*="grid"] > div,
  [class*="serv"] > div,
  [class*="card"] {
    min-width: 0 !important;
    overflow: hidden !important;
    padding-left: 8px !important;
    padding-right: 8px !important;
  }

  [class*="grid"] h3,
  [class*="grid"] p,
  [class*="grid"] span,
  [class*="serv"] h3,
  [class*="serv"] p,
  [class*="serv"] span {
    white-space: normal !important;
    word-break: break-word !important;
    overflow-wrap: anywhere !important;
    max-width: 100% !important;
  }

  [class*="serv"] h3 {
    font-size: 12px !important;
    line-height: 1.25 !important;
  }

  [class*="serv"] p {
    font-size: 10.5px !important;
    line-height: 1.25 !important;
  }
</style>
</head>
<body>

<div class="container">
<!-- Cinta animada superior -->
    <div class="top-marquee">
      <div class="marquee">
   <span> GARANTÍA DE 2 AÑOS &nbsp;✦&nbsp; ATENCIÓN 24/7 &nbsp;✦&nbsp; ORO LAMINADO 18K · PLATA LEY 925 &nbsp;✦&nbsp;</span>
<span> GARANTÍA DE 2 AÑOS &nbsp;✦&nbsp; ATENCIÓN 24/7 &nbsp;✦&nbsp; ORO LAMINADO 18K · PLATA LEY 925 &nbsp;✦&nbsp;</span>     
    </div>
  <!-- Encabezado -->
  <div class="header">
     <div class="eagle-wrap">
          <img src="/static/logo.jpeg" alt="Aura Store" style="width: 100%; height: 100%; object-fit: cover; mix-blend-mode: lighten; filter: brightness(0.95) contrast(1.12) saturate(1.15);">
    </div>
    <div class="brand-title">AURA STORE</div>
  </div>
<!-- Tarjetas informativas -->
    <div class="info-cards">
      <div class="info-card">
        <div class="info-label">ENVÍOS SEGUROS</div>
        <div class="info-text">Despachos rápidos y asegurados a toda Colombia.</div>
      </div>
      <div class="info-card">
        <div class="info-label">CALIDAD PREMIUM</div>
        <div class="info-text">Piezas exclusivas en oro laminado 18k y accesorios de lujo.</div>
      </div>
      <div class="info-card">
        <div class="info-label">ATENCIÓN DIRECTA</div>
        <div class="info-text">Asesoría personalizada y pedidos inmediatos por WhatsApp.</div>
      </div>
    </div>
  <!-- Buscador -->
  <div class="search-box">
    <svg viewBox="0 0 24 24" fill="none" stroke-width="2">
      <circle cx="11" cy="11" r="8"></circle>
      <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
    </svg>
    <input type="text" id="searchInput" placeholder="Buscar relojes, joyas, ropa...">
  </div>

  <!-- Categorías -->
  <div class="cats" id="catContainer">
    {% for cat in categorias %}
      <button class="{% if loop.first %}active{% endif %}" data-cat="{{ cat }}">{{ cat }}</button>
    {% endfor %}
  </div>

  <!-- Catálogo -->
  <h2 class="sec-title">Catálogo Exclusivo</h2>
  <div class="grid-prod" id="prodGrid">
    {% for p in productos %}
    <div class="card" data-cat="{{ p.categoria }}" data-name="{{ p.nombre | lower }}">
      <div>
        <div class="card-img-box">
          <img src="{{ p.img }}" alt="{{ p.nombre }}" loading="lazy">
        </div>
        <h3>{{ p.nombre }}</h3>
      </div>
      <div>
        <div class="precio">{{ p.precio_fmt }}</div>
        <button type="button" class="btn-add-cart" onclick="agregarAlPedido('{{ p.nombre }}', '{{ p.precio_fmt }}')">
            Agregar al pedido
          </button>
      </div>
    </div>
    {% endfor %}
  </div>
  <div class="no-results" id="noResults">No se encontraron productos con ese criterio.</div>

  <!-- Servicios -->
    <div class="serv-section">
      <div class="serv-header">
        <h2>SERVICIOS AURA</h2>
      </div>
      <div class="grid-serv">
        {% for s in servicios %}
        <div class="serv-card">
          <div class="serv-top">
            <div class="serv-icon">
              {% if s.icono == 'gps' %}
              <svg viewBox="0 0 24 24"><path d="M13 3L4 14h7l-2 7 9-11h-7l2-7z"/></svg>
              {% elif s.icono == 'agro' %}
              <svg viewBox="0 0 24 24"><path d="M12 22v-9m0 0c-3 0-6-2.5-6-6 3 0 6 2.5 6 6zm0 0c3 0 6-2.5 6-6-3 0-6 2.5-6 6zm0-6V3m-3 3l3-3 3 3"/></svg>
              {% elif s.icono == 'design' %}
              <svg viewBox="0 0 24 24"><path d="M17 3a2.83 2.83 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5L17 3z"/></svg>
              {% elif s.icono == 'capital' %}
              <svg viewBox="0 0 24 24"><path d="M3 21h18M3 10h18M5 6l7-3 7 3M4 10v11m16-11v11M8 14v3m4-3v3m4-3v3"/></svg>
              {% elif s.icono == 'motor' %}
              <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>
              {% elif s.icono == 'marketing' %}
              <svg viewBox="0 0 24 24"><path d="M18 8a3 3 0 0 1 0 6M3 11v2a1 1 0 0 0 1 1h3l5 4V6L7 10H4a1 1 0 0 0-1 1z"/></svg>
              {% elif s.icono == 'socio' %}
              <svg viewBox="0 0 24 24"><path d="M16 11l-4 4-4-4m-5 1l5-5 4 4 4-4 5 5"/></svg>
              {% else %}
              <svg viewBox="0 0 24 24"><path d="M6 3h12l4 6-10 13L2 9l4-6zM2 9h20M12 22L8 9l4-6 4 6-4 13"/></svg>
              {% endif %}
            </div>
            <h3>{{ s.nombre }}</h3>
          </div>
          
          {% if s.subtitulo %}
          <p class="serv-sub">{{ s.subtitulo }}</p>
          {% endif %}
          
          {% if s.descripcion %}
          <p class="serv-desc">{{ s.descripcion }}</p>
          {% endif %}
          
          <a href="{{ s.wa }}" target="_blank" class="btn-serv-wa">
            Cotizar por WhatsApp
            <svg viewBox="0 0 24 24" width="14" height="14" fill="currentColor"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.299.045-.677.063-1.092-.069-.252-.08-.575-.187-.988-.365-1.739-.751-2.874-2.502-2.961-2.617-.087-.116-.708-.94-.708-1.793s.448-1.273.607-1.446c.159-.173.346-.217.462-.217l.332.006c.106.005.249-.04.39.298.144.347.491 1.2.534 1.287.043.087.072.188.014.304-.058.116-.087.188-.173.289l-.26.304c-.087.086-.177.18-.076.354.101.174.449.741.964 1.201.662.591 1.221.774 1.394.86s.274.072.376-.043c.101-.116.433-.506.549-.68.116-.173.231-.145.39-.087s1.011.477 1.184.564.289.13.332.202c.045.072.045.419-.1.824z"/></svg>
          </a>
        </div>
        {% endfor %}
      </div>
      <div class="serv-footer">Atención 24/7 • Exclusivo • Premium</div>
    </div>
  

  <!-- Pie de página -->
  <div class="footer">
    <a href="{{ wa_general }}" target="_blank" class="btn-wa-main">
      Atención Personalizada • {{ numero_visible }}
    </a>
    <p>© 2026 AURA STORE • Todos los derechos reservados</p>
  </div>
</div>
<!-- Barra flotante inferior del pedido -->
  <div id="cart-bar" class="cart-bar" style="display: none;">
    <div class="cart-info">
      <div class="cart-label">TU PEDIDO</div>
      <div id="cart-summary" class="cart-summary">0 productos · $0</div>
    </div>
    <div class="cart-actions">
      <button type="button" class="btn-cart-ver" onclick="abrirModalPedido()">Ver</button>
      <button type="button" class="btn-cart-enviar" onclick="enviarPedidoWhatsApp()">
        <svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.299.045-.677.063-1.092-.069-.252-.08-.575-.187-.988-.365-1.739-.751-2.874-2.502-2.961-2.617-.087-.116-.708-.94-.708-1.793s.448-1.273.607-1.446c.159-.173.346-.217.462-.217l.332.006c.106.005.249-.04.39.298.144.347.491 1.2.534 1.287.043.087.072.188.014.304-.058.116-.087.188-.173.289l-.26.304c-.087.086-.177.18-.076.354.101.174.449.741.964 1.201.662.591 1.221.774 1.394.86s.274.072.376-.043c.101-.116.433-.506.549-.68.116-.173.231-.145.39-.087s1.011.477 1.184.564.289.13.332.202c.045.072.045.419-.1.824z"/></svg>
        Enviar
      </button>
    </div>
  </div>

  <!-- Ventana emergente para ver y editar el pedido -->
  <div id="cart-modal" class="cart-modal" style="display: none;">
    <div class="cart-modal-box">
      <div class="cart-modal-header">
        <h3>Tu Pedido Actual</h3>
        <button type="button" class="btn-close-modal" onclick="cerrarModalPedido()">✕</button>
      </div>
      <div id="cart-items-list" class="cart-items-list"></div>
      <div class="cart-modal-footer">
        <div id="cart-modal-total" class="cart-modal-total">Total: $0</div>
        <button type="button" class="btn-cart-enviar full" onclick="enviarPedidoWhatsApp()">
          Enviar Pedido por WhatsApp
        </button>
      </div>
    </div>
  </div>
<script>
let pedido = [];
  const NUMERO_WA = "{{ numero_visible or '573137675679' }}".replace(/\D/g, '');

  function parsePrecio(textoPrecio) {
    return parseInt(String(textoPrecio).replace(/\D/g, ''), 10) || 0;
  }

  function formatoPesos(valor) {
    return '$' + valor.toLocaleString('es-CO');
  }

  function agregarAlPedido(nombre, precioTexto) {
    const precio = parsePrecio(precioTexto);
    const existente = pedido.find(item => item.nombre === nombre);
    if (existente) {
      existente.cantidad += 1;
    } else {
      pedido.push({ nombre, precio, cantidad: 1 });
    }
    actualizarBarraCarrito();
  }

  function cambiarCantidad(index, delta) {
    pedido[index].cantidad += delta;
    if (pedido[index].cantidad <= 0) {
      pedido.splice(index, 1);
    }
    actualizarBarraCarrito();
    renderizarListaModal();
    if (pedido.length === 0) cerrarModalPedido();
  }

  function actualizarBarraCarrito() {
    const barra = document.getElementById('cart-bar');
    const resumen = document.getElementById('cart-summary');
    const totalItems = pedido.reduce((acc, el) => acc + el.cantidad, 0);
    const totalPlata = pedido.reduce((acc, el) => acc + (el.precio * el.cantidad), 0);

    if (totalItems > 0) {
    barra.style.setProperty('display', 'flex', 'important');
    const etiqueta = totalItems === 1 ? '1 producto' : totalItems + ' productos';
      resumen.textContent = etiqueta + ' · ' + formatoPesos(totalPlata); 
    } else {
    barra.style.setProperty('display', 'none', 'important');
    }
  }

  function abrirModalPedido() {
    renderizarListaModal();
  document.getElementById('cart-modal').style.setProperty('display', 'flex', 'important');
  }

  function cerrarModalPedido() {
   document.getElementById('cart-modal').style.setProperty('display', 'none', 'important');
  }

  function renderizarListaModal() {
    const lista = document.getElementById('cart-items-list');
    const totalEl = document.getElementById('cart-modal-total');
    lista.innerHTML = '';
    let totalPlata = 0;

    pedido.forEach((item, idx) => {
      const subtotal = item.precio * item.cantidad;
      totalPlata += subtotal;
    lista.innerHTML +=
        '<div class="cart-item-row">' +
          '<div>' +
            '<div class="cart-item-name">' + item.nombre + '</div>' +
            '<div class="cart-item-price">' + formatoPesos(item.precio) + ' c/u · Subtotal: ' + formatoPesos(subtotal) + '</div>' +
          '</div>' +
          '<div class="cart-qty-controls">' +
            '<button type="button" class="btn-qty" onclick="cambiarCantidad(' + idx + ', -1)">-</button>' +
            '<span>' + item.cantidad + '</span>' +
            '<button type="button" class="btn-qty" onclick="cambiarCantidad(' + idx + ', 1)">+</button>' +
          '</div>' +
        '</div>';
    });
    totalEl.textContent = 'Total: ' + formatoPesos(totalPlata);  
  }

  function enviarPedidoWhatsApp() {
    if (pedido.length === 0) return;
    let mensaje = "Hola AURA STORE, quiero realizar el siguiente pedido:\n\n";
    let totalPlata = 0;

    pedido.forEach(item => {
      const subtotal = item.precio * item.cantidad;
      totalPlata += subtotal;
     mensaje += "• " + item.cantidad + "x " + item.nombre + " - " + formatoPesos(subtotal) + "\n";
    });

    mensaje += "\n*Total del pedido: " + formatoPesos(totalPlata) + "*";
   const url = "https://wa.me/" + NUMERO_WA + "?text=" + encodeURIComponent(mensaje);
    window.open(url, "_blank");
    }
    </script>
  <script>
  const searchInput = document.getElementById('searchInput');
  const catButtons = document.querySelectorAll('#catContainer button');
  const cards = document.querySelectorAll('#prodGrid .card');
  const noResults = document.getElementById('noResults');

  let currentCat = 'Todo';
  let currentSearch = '';

  function filterProducts() {
    let visibleCount = 0;
    cards.forEach(card => {
      const cat = card.getAttribute('data-cat');
      const name = card.getAttribute('data-name');
      const matchCat = (currentCat === 'Todo' || cat === currentCat);
      const matchSearch = name.includes(currentSearch);

      if (matchCat && matchSearch) {
        card.classList.remove('hidden');
        visibleCount++;
      } else {
        card.classList.add('hidden');
      }
    });
    noResults.style.display = visibleCount === 0 ? 'block' : 'none';
  }

  catButtons.forEach(btn => {
    btn.addEventListener('click', () => {
      catButtons.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      currentCat = btn.getAttribute('data-cat');
      filterProducts();
    });
  });

  searchInput.addEventListener('input', (e) => {
    currentSearch = e.target.value.toLowerCase().trim();
    filterProducts();
  });
</script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(
        HTML,
        productos=PRODUCTOS,
        servicios=SERVICIOS,
        categorias=CATEGORIAS,
        wa_general=WA_GENERAL,
        numero_visible=NUMERO_VISIBLE
    )
import os

if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", 5000))
    app.run(debug=False, host="0.0.0.0", port=puerto)