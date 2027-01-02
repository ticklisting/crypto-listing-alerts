[English](README.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md) · Español · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [한국어](README.ko.md)

# Alertas gratis de nuevos listados en Upbit, Binance y Bithumb

**Recibes un mensaje por cada nuevo listado que detectamos, en Telegram, Discord o Slack, gratis y sin tarjeta. Lo más sencillo es el bot [@ticklisting_bot](https://t.me/ticklisting_bot): ábrelo y pulsa Iniciar. Si quieres tu propio canal o tus propias reglas, aquí tienes un programa en Python, un solo archivo.**

También puedes añadir el bot a tu grupo o canal. Escribe en inglés hasta que elijas otro idioma en /settings. [Cómo funcionan las alertas](https://ticklisting.com/es/alerts/) · [Preguntas y respuestas](https://ticklisting.com/es/answers/listing-alerts-telegram/)

| Exchange | Listado | Deslistado |
|---|---|---|
| Upbit | sí | sí |
| Bithumb | sí | sí |
| Binance | sí | sí |
| Robinhood | sí | no |
| Coinbase | sí | no |
| Hyperliquid | sí | no |

La tabla muestra lo que envía el bot. El programa en Python escucha nuestro WebSocket, que transmite ahora Upbit; los demás exchanges vendrán después.

En Upbit, nuestro detector suele ver un listado 13 ms antes del primer salto del precio (46 monedas en 2026). La alerta gratis sale 3 segundos después que la del plan Pro; Telegram, Discord o Slack necesitan además su propio tiempo.

## Tu propio programa: cinco pasos

1. Descarga este repositorio y mira tres ejemplos. No hace falta clave y no se envía nada:

   ```sh
   git clone https://github.com/ticklisting/crypto-listing-alerts && cd crypto-listing-alerts
   python listing_alerts.py --dry
   ```

2. Instala la única biblioteca que usa (Python 3.10 o posterior):

   ```sh
   python -m pip install -r requirements.txt
   ```

3. Consigue la clave gratis: [crea una cuenta](https://ticklisting.com/es/signup/?plan=free&src=alerts-repo) y abre el apartado de claves de API. Te pide la dirección IP de tu ordenador en internet; la clave funciona solo desde ella. Usa la que lleva puntos (IPv4): la muestra `curl -4 https://ticklisting.com/cdn-cgi/trace` en la línea `ip=`.

4. Crea un archivo llamado `.env` junto al programa. Indica el chat que quieras; pueden ser varios:

   ```
   TICKLISTING_KEY=tu clave gratis

   TELEGRAM_TOKEN=el token que @BotFather dio a tu bot
   TELEGRAM_CHAT=el número de tu chat

   DISCORD_WEBHOOK=https://discord.com/api/webhooks/…
   SLACK_WEBHOOK=https://hooks.slack.com/services/…
   ```

   El número de un chat de Telegram: escribe algo a tu bot, abre `https://api.telegram.org/bot<token>/getUpdates` y toma `chat` → `id`.

5. Inícialo y déjalo funcionando. El ordenador debe quedarse encendido:

   ```sh
   python listing_alerts.py
   ```

## Ajustes en `.env`

- `KINDS=listing,delisting,caution`: también deslistados y advertencias de Upbit; sin la línea, solo nuevos listados
- `TESTS=1`: también las señales de prueba del servicio, marcadas «TEST, not real»

## Conviene saber

- La clave gratis tiene una conexión y funciona desde una sola dirección IP. Si tu dirección cambia, cámbiala en tu cuenta.
- `IP_NOT_ALLOWED`: la clave es de otra dirección o hay una VPN activada. `REPLACED`: el programa se ha iniciado otra vez y sigue el más reciente. `AUTH_FAILED`: la clave se creó antes del 2 de enero de 2027 o está revocada; crea una nueva.
- Si se corta la conexión, se restablece sola y se envía lo que llegó en los últimos 15 minutos.
- Algún listado puede escaparse o llegar sin el nombre de la moneda. Lo que decide es el anuncio del exchange.
- Para comprar a mano, estas alertas llegan tarde, como todas: diez segundos después de un listado en Upbit, la mayor parte de la subida típica ya ha pasado. [¿Es tarde para comprar?](https://ticklisting.com/es/answers/is-it-too-late-to-buy-after-a-listing/)
- El programa solo envía alertas. No pone órdenes y nunca pide una clave de exchange. Tus claves se quedan en `.env`; no subas nunca ese archivo.

Las señales son información, no un consejo. El código y el texto se escribieron con IA y se probaron. Preguntas: abre un issue o escribe a support@ticklisting.com. Licencia: MIT.
