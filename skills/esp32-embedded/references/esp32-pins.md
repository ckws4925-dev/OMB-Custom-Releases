# ESP32 pin pitfalls (verify against the exact module datasheet)

Sources: Espressif ESP32 Datasheet v4.x §2 (pin definitions, strapping), ESP32-S3 Datasheet v1.x §2–3, ESP32-S3-WROOM-1 datasheet (N16R8 uses octal PSRAM).

## ESP32 (classic)
- GPIO 6–11: SPI flash — never use.
- GPIO 34–39: input only, no internal pull-ups/downs.
- Strapping: 0 (boot), 2, 5, 12 (MTDI: sets flash voltage — pulled HIGH at boot breaks 3.3 V flash modules), 15.
- ADC2 (0,2,4,12–15,25–27) unusable while Wi-Fi runs → use ADC1 (32–39).
- UART0 = GPIO1 TX / GPIO3 RX (USB serial).
- Safe general I/O: 4, 13, 14, 16–19, 21–23, 25–27, 32, 33.
- Default I²C: SDA 21 / SCL 22. Default VSPI: 18 SCK, 19 MISO, 23 MOSI, 5 CS.

## ESP32-S3
- GPIO 26–32: flash. GPIO 33–37: octal PSRAM on R8 modules (N8R8, N16R8).
- Strapping: 0, 3, 45, 46.
- Native USB: 19 (D−) / 20 (D+).
- UART0: 43 TX / 44 RX.
- ADC2 = GPIO 11–20 (Wi-Fi conflict); ADC1 = GPIO 1–10.
- RGB LED on DevKitC-1 v1.1: GPIO 38 (v1.0: GPIO 48).

## Serial / baud debugging
Garbage at 921600 → try 115200; boot ROM log is 115200 on ESP32 (S3: 115200 on UART0, or USB-CDC if enabled with "USB CDC On Boot").
