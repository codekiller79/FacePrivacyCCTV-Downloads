# FacePrivacy CCTV

<p align="center">
  <img src="assets/logo.png" alt="Logotipo de FacePrivacy CCTV" width="120">
</p>

**Anonimización selectiva de videovigilancia con decisión humana obligatoria.**

Desarrollado por **Marco Serra**.

[English](README.md) · [Português (Portugal)](README.pt-PT.md) · **Español**

**Estadísticas de descargas:** [docs/download-stats.md](docs/download-stats.md)

FacePrivacy CCTV es una aplicación de escritorio para Linux y Windows (PySide6 +
OpenCV + FFmpeg) que detecta rostros y matrículas en vídeos de videovigilancia,
los sigue en el tiempo y permite al operador decidir, elemento a elemento, qué
debe anonimizarse y qué puede permanecer visible. **Todo el procesamiento de
vídeo es local**: ningún vídeo, fotograma o rostro sale del ordenador.

> Las capturas usan vídeo sintético de prueba y una imagen pública de rostro de
> prueba. No se muestra ninguna grabación CCTV privada.

## Capturas de pantalla

| Ventana principal | Detección y anonimización de rostros |
| --- | --- |
| ![Ventana principal con vídeo, timeline y propiedades](assets/screenshots/main-window.png) | ![Trayectoria de rostro marcada para anonimización](assets/screenshots/face-anonymisation.png) |

| Búsqueda facial (experimental) | Búsqueda forense visual |
| --- | --- |
| ![Diálogo de búsqueda facial con candidatos](assets/screenshots/face-search.png) | ![Diálogo de búsqueda visual con resultados](assets/screenshots/visual-search.png) |

| Miniatura ampliada | Inspector detallado |
| --- | --- |
| ![Vista previa ampliada de un resultado](assets/screenshots/visual-search-hover.png) | ![Ventana de inspección con zoom y navegación](assets/screenshots/visual-search-inspector.png) |

| Laboratorio Forense (clásico) | Laboratorio Forense (superresolución IA) |
| --- | --- |
| ![Laboratorio forense con comparación lado a lado](assets/screenshots/forensic-lab.png) | ![Laboratorio forense con superresolución IA local](assets/screenshots/forensic-lab-ai.png) |

![Diálogo de exportación](assets/screenshots/export.png)

## Funcionalidades

### Estables
- **Anonimización de rostros**: detección YuNet ONNX local, seguimiento temporal y decisiones por trayectoria (anonimizar / mantener visible / por decidir). La IA nunca decide.
- **Anonimización de matrículas** con un segundo motor ONNX independiente (YuNet LPD, Apache 2.0). Sin OCR: los números nunca se leen ni se guardan.
- **Revisión manual**: dividir/unir trayectorias, keyframes, máscaras manuales, intervalos de revisión y filtros de confianza.
- **Exportación H.264** con verificación independiente y protección opcional por contraseña AES-256-GCM.
- **Decisión humana obligatoria** antes de exportar; bloqueada mientras haya rostros pendientes.
- **Proyectos** (`.fpcctv`), autoguardado/recuperación, deshacer/rehacer y análisis por lotes.
- **Licenciamiento offline** (Ed25519), demostración de 5 minutos, licencias anuales y actualización con checkpoint y rollback.
- **Interfaz en portugués, inglés y español**, cambiable en tiempo real.
- **Reproducción optimizada**: cola de decodificación limitada, ritmo correcto y sin fotogramas antiguos tras un seek; 1080p a ~60 FPS con 100 máscaras en los benchmarks locales.

### Experimentales
- **Búsqueda facial (SFace, Apache 2.0)**: referencia por fotografía o rostro seleccionado; candidatos ordenados para revisión humana. La similitud **no** es prueba de identidad.
- **Búsqueda forense visual (Tiny YOLOv3, MIT)**: por objeto, color estimado de ropa/vehículo, horario, zona y duración mínima, sobre un índice SQLite privado.
- **Laboratorio Forense de Imagen**: selección de región, filtros clásicos, fusión multi-frame, comparación antes/después e informe técnico con SHA-256.
- **Superresolución IA local**: Sub-Pixel CNN (Apache 2.0) y modelos Real-ESRGAN opcionales si los pesos están localmente (los pesos Real-ESRGAN **no** se redistribuyen).
- **Magic Brush**: segmentación GrabCut guiada por trazos, seguimiento multicanal, parada segura al perder el objetivo y reanudación tras corrección.

### Limitaciones conocidas
- La IA se ejecuta en CPU. Los providers ONNX de GPU (ROCm/MIGraphX, CUDA/TensorRT) se detectan pero no se validaron aquí; la aplicación siempre indica el backend realmente usado.
- Rostros muy pequeños u ocluidos pueden escaparse; las máscaras manuales están siempre disponibles.
- El modelo de matrículas incluido se entrenó con matrículas chinas y puede ser más débil en matrículas PT/UE.
- La superresolución puede crear detalles estimados. Nunca se usa para confirmar identidad, leer matrículas o cambiar decisiones de anonimización automáticamente.
- Windows: la arquitectura es portable, pero esta build 2.1.7 solo se validó en Linux. El instalador Windows más reciente es el 2.1.6.

## Requisitos

| Categoría | Información |
| --- | --- |
| Sistemas operativos | Linux x86_64 (probado en Bazzite/Fedora); Windows 11 x64 para el instalador 2.1.6 |
| Arquitectura | x86_64 |
| Procesamiento | CPU (multihilo); GPU solo para codificadores H.264 comprobados con prueba real (VA-API/NVENC cuando disponibles) |
| GPU | Aceleración AMD/NVIDIA solo donde hay backend real; la inferencia IA está en CPU |
| Vídeo | Formatos aceptados por FFmpeg/FFprobe (validado con MP4 H.264) |
| Exportación | H.264 (libx264; VA-API/NVENC cuando se prueban) |
| Modelos de IA | YuNet, YuNet LPD, UltraFace, BlazeFace, SFace, Sub-Pixel CNN, Tiny YOLOv3 |
| Internet | No se necesita para procesar vídeo; solo activación/actualizaciones |
| Disco | ≈1 GB para la distribución Linux descomprimida (medido) |
| Memoria | Sin mínimo oficial medido; el sistema de desarrollo tiene 48 GB de RAM |
| Licencia | Propietaria, `LicenseRef-proprietary` |

## Descargas

| Plataforma | Versión | Enlace |
| --- | --- | --- |
| Linux x86_64 (completa) | 2.1.7 | [FacePrivacyCCTV-Linux-x86_64-2.1.7.tar.gz](https://github.com/codekiller79/FacePrivacyCCTV-Downloads/releases/download/v2.1.7/FacePrivacyCCTV-Linux-x86_64-2.1.7.tar.gz) |
| Actualización Linux 2.1.6 → 2.1.7 | 2.1.7 | [package-2.1.6-to-2.1.7-linux.zip](https://github.com/codekiller79/FacePrivacyCCTV-Downloads/releases/download/v2.1.7/package-2.1.6-to-2.1.7-linux.zip) |
| Windows 11 x64 | 2.1.6 | [FacePrivacyCCTV-Setup-2.1.6-Windows11-x64.exe](https://github.com/codekiller79/FacePrivacyCCTV-Downloads/releases/download/v2.1.6/FacePrivacyCCTV-Setup-2.1.6-Windows11-x64.exe) |
| Flatpak | 2.1.7 | [faceprivacy.flatpakrepo](https://codekiller79.github.io/FacePrivacyCCTV-Flatpak/faceprivacy.flatpakrepo) |

Todas las releases: <https://github.com/codekiller79/FacePrivacyCCTV-Downloads/releases>

## Instalación

### Linux (nativo)

```bash
# 1. Descargue el tarball y SHA256SUMS.txt de la release v2.1.7
sha256sum -c SHA256SUMS.txt --ignore-missing
tar -xzf FacePrivacyCCTV-Linux-x86_64-2.1.7.tar.gz -C FacePrivacyCCTV
./FacePrivacyCCTV/FacePrivacyCCTV.bin
```

Las actualizaciones usan el manifiesto firmado de cada release; la aplicación crea un checkpoint y puede revertir. Ver [docs/INSTALL-LINUX.md](docs/INSTALL-LINUX.md).

### Windows

Use el instalador 2.1.6 anterior en Windows 11 x64. **Todavía no existe una build Windows 2.1.7 validada.** Ver [docs/INSTALL-WINDOWS.md](docs/INSTALL-WINDOWS.md).

### Flatpak

```bash
flatpak remote-add --user --if-not-exists faceprivacycctv \
  https://codekiller79.github.io/FacePrivacyCCTV-Flatpak/faceprivacy.flatpakrepo
flatpak install --user faceprivacycctv io.github.codekiller79.FacePrivacyCCTV
flatpak update --user io.github.codekiller79.FacePrivacyCCTV
```

Repositorio OSTree firmado (GPG) alojado en GitHub Pages. **No está en Flathub.** Detalles en [docs/INSTALL-FLATPAK.md](docs/INSTALL-FLATPAK.md).

## Documentación

- [Funcionalidades y estado](docs/FEATURES.md)
- [Instalación en Linux](docs/INSTALL-LINUX.md)
- [Instalación en Windows](docs/INSTALL-WINDOWS.md)
- [Flatpak](docs/INSTALL-FLATPAK.md)
- [Releases](docs/RELEASES.md)
- [FAQ](docs/FAQ.md)
- [Privacidad](docs/PRIVACY.md)

## Privacidad

Todo el vídeo, las imágenes y la inferencia de IA permanecen en la máquina. Sin telemetría. Sin IA en la nube. Declaración completa en [docs/PRIVACY.md](docs/PRIVACY.md).

> El software ayuda a reducir la exposición de datos personales, pero **no** es automáticamente conforme al RGPD ni garantiza una anonimización perfecta. La evaluación jurídica y la responsabilidad del uso son del operador.

## Licencia

La aplicación es **propietaria** (`LicenseRef-proprietary`). El uso requiere una licencia del autor. Los componentes y modelos de terceros mantienen sus licencias; ver `THIRD_PARTY_LICENSES.md` en la distribución de la aplicación.
