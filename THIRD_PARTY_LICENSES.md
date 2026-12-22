# Licenças de terceiros

A FacePrivacy CCTV utiliza os componentes abaixo. Este documento é informativo e
não substitui a leitura das licenças originais antes de distribuir o produto.

| Componente | Versão no sistema | Licença | Uso |
| --- | --- | --- | --- |
| PySide6 / Qt (QtMultimedia) | 6.12.1 | LGPLv3 (ou comercial Qt) | Interface gráfica e áudio |
| OpenCV (opencv-python) | 5.1.0 | Apache 2.0 | Descodificação, DNN, máscaras |
| NumPy | 2.5.5 | BSD-3-Clause | Buffers de fotogramas |
| cryptography | 51.0.1 | Apache 2.0 ou BSD-3-Clause | Encriptação AES-256-GCM das exportações |
| FFmpeg / FFprobe | 9.0.2 (sistema) | LGPL 2.1+ (builds com GPL/libx264: GPLv2+; `--enable-nonfree` não redistribuível) | Leitura, exportação |
| libx264 | binário do sistema | GPLv2+ ou licença comercial x264 | Codificador H.264 CPU |
| Modelo YuNet ONNX | 2023mar | MIT © 2020 Shiqi Yu | Deteção facial |
| Modelo YuNet LPD ONNX | 2023mar | Apache 2.0 (OpenCV Zoo, © contribuição Dong Xu / watrix.ai) | Deteção de matrículas |
| Modelo BlazeFace ONNX (MediaPipe) | conversão de fernandotonon/QtMeshEditor-blazeface-onnx | Apache 2.0 (MediaPipe, Google) | Deteção facial experimental |
| Modelo UltraFace RFB-320 ONNX | RFB-320 | MIT © 2019 linzai | Deteção facial experimental |
| Modelo SFace ONNX (OpenCV Zoo) | face_recognition_sface_2021dec | Apache 2.0 (OpenCV Zoo) | Embeddings faciais da pesquisa experimental |
| Modelo Sub-Pixel CNN ONNX (ONNX Model Zoo) | super-resolution-10 | Apache 2.0 (ONNX Model Zoo) | Super-resolução experimental do laboratório forense |
| Modelo Real-ESRGAN x4plus ONNX | RealESRGAN_x4plus | BSD-3-Clause (código; pesos sem declaração oficial separada - uso experimental local autorizado) | Super-resolução experimental |
| Modelo Real-ESRGAN general-x4v3 ONNX | realesr-general-x4v3 | BSD-3-Clause (código; pesos sem declaração oficial separada - uso experimental local autorizado) | Super-resolução experimental |
| Modelo Tiny YOLOv3 ONNX (ONNX Model Zoo) | tiny-yolov3-11 | MIT | Deteção de objetos da pesquisa forense experimental |
| pytest (desenvolvimento) | última | MIT | Testes |

## Obrigações principais para distribuição

### PySide6 / Qt - LGPLv3
- Fornecer o texto da LGPLv3 e avisos de copyright.
- Ligação dinâmica às bibliotecas Qt (não estático), permitir que o utilizador
  substitua/religue as bibliotecas Qt.
- Disponibilizar o código-fonte das versões das bibliotecas Qt usadas (ou oferta válida).
- Alternativa: licença comercial Qt.

### FFmpeg e libx264
- O FFmpeg do sistema foi compilado com `--enable-gpl --enable-libx264 --enable-nonfree`
  nesta máquina (ver `ffmpeg -version`). Builds com `--enable-nonfree` **não podem ser
  redistribuídos**.
- A aplicação **não incorpora** FFmpeg: invoca o executável do sistema. Para
  distribuição comercial, use um FFmpeg com licenciamento compatível (LGPL) ou cumpra
  a GPL do conjunto, e obtenha licença comercial da x264 se evitar a GPL.
- `h264_vaapi` faz parte do FFmpeg; `libx264` é GPL.

### OpenCV - Apache 2.0
- Incluir o aviso de licença e a lista de alterações, se modificado.

### NumPy - BSD-3-Clause
- Incluir o aviso de copyright e a licença.

### cryptography - Apache 2.0 ou BSD-3-Clause
- Incluir o texto da licença escolhida (dupla licença) e avisos de copyright.

### Modelo YuNet - MIT
- Incluir o seguinte aviso ao redistribuir o modelo:
```
MIT License

Copyright (c) 2020 Shiqi Yu <shiqi.yu@gmail.com>

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### Modelo YuNet LPD - Apache 2.0
- Copyright OpenCV Zoo; modelo contribuído por Dong Xu (watrix.ai).
- O texto completo da licença acompanha a instalação em
  `resources/models/LICENSE-opencv-zoo-lpd-yunet.txt`; inclua-o em qualquer redistribuição.

### Modelo BlazeFace - Apache 2.0
- MediaPipe BlazeFace short-range (Google), convertido para ONNX por
  fernandotonon/QtMeshEditor-blazeface-onnx.
- Pesos e código original sob Apache 2.0; o texto completo acompanha a
  instalação em `resources/models/LICENSE-blazeface-apache-2.0.txt` e a
  atribuição em `resources/models/NOTICE-blazeface.txt`.

### Imagem de teste
`tests/assets/face_sample.png`: fotografia pública da NASA (domínio público),
obtida do projeto scikit-image (BSD-3). Usada apenas em testes automatizados.

## Ferramentas de compilação (não distribuídas com a aplicação)

- **Nuitka** (AGPLv3): compilador usado para gerar o executável. A Nuitka não
  reclama direitos sobre o programa que compila; a licença da aplicação compilada
  não é alterada pela ferramenta. Reveja os termos antes de uma distribuição comercial.
- **patchelf** (GPLv3): utilitário usado durante a compilação.
- **pytest** (MIT): apenas para os testes.

## Licença da aplicação

O código original da FacePrivacy CCTV fica sob a licença escolhida pelo titular do
projeto. Não foi incluída uma licença definitiva nesta fase - antes de vender ou
distribuir, defina-a (proprietária ou open source) em coordenação com as obrigações
acima.
