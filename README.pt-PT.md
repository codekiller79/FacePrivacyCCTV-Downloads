# FacePrivacy CCTV

<p align="center">
  <img src="assets/logo.png" alt="Logótipo do FacePrivacy CCTV" width="120">
</p>

**Anonimização seletiva de videovigilância com decisão humana obrigatória.**

Desenvolvido por **Marco Serra**.

[English](README.md) · **Português (Portugal)** · [Español](README.es.md)

**Estatísticas de downloads:** [docs/download-stats.md](docs/download-stats.md)

O FacePrivacy CCTV é uma aplicação de secretária para Linux e Windows (PySide6
+ OpenCV + FFmpeg) que deteta rostos e matrículas em vídeos de videovigilância,
os acompanha no tempo e permite ao operador decidir, elemento a elemento, o que
deve ser anonimizado e o que pode permanecer visível. **Todo o processamento de
vídeo é local**: nenhum vídeo, fotograma ou rosto sai do computador.

> As capturas usam vídeo sintético de teste e uma imagem pública de rosto de
> teste. Não é mostrada qualquer gravação CCTV privada.

## Capturas de ecrã

| Janela principal | Deteção e anonimização de rostos |
| --- | --- |
| ![Janela principal com vídeo, timeline e propriedades](assets/screenshots/main-window.png) | ![Trajetória de rosto marcada para anonimização](assets/screenshots/face-anonymisation.png) |

| Pesquisa facial (experimental) | Pesquisa forense visual |
| --- | --- |
| ![Diálogo de pesquisa facial com lista de candidatos](assets/screenshots/face-search.png) | ![Diálogo de pesquisa visual com resultados](assets/screenshots/visual-search.png) |

| Miniatura ampliada | Inspetor detalhado |
| --- | --- |
| ![Pré-visualização ampliada de um resultado](assets/screenshots/visual-search-hover.png) | ![Janela de inspeção com zoom e navegação de fotogramas](assets/screenshots/visual-search-inspector.png) |

| Laboratório Forense (clássico) | Laboratório Forense (super-resolução IA) |
| --- | --- |
| ![Laboratório forense com comparação lado a lado](assets/screenshots/forensic-lab.png) | ![Laboratório forense com super-resolução IA local](assets/screenshots/forensic-lab-ai.png) |

![Diálogo de exportação](assets/screenshots/export.png)

## Funcionalidades

### Estáveis
- **Anonimização de rostos**: deteção YuNet ONNX local, tracking temporal e decisões por trajetória (anonimizar / manter visível / por decidir). A IA nunca decide.
- **Anonimização de matrículas** com um segundo motor ONNX independente (YuNet LPD, Apache 2.0). Sem OCR: os números das matrículas nunca são lidos nem guardados.
- **Ferramentas de revisão manual**: dividir/unir trajetórias, keyframes, máscaras manuais, intervalos de revisão e filtros de confiança.
- **Exportação H.264** com verificação independente (codec, resolução, duração, áudio, fotogramas, descodificação completa) e proteção opcional por password AES-256-GCM.
- **Decisão humana obrigatória** antes da exportação; bloqueada enquanto houver rostos por decidir.
- **Projetos** (`.fpcctv`), autosave/recuperação, undo/redo e análise em lote.
- **Licenciamento offline** (Ed25519), demonstração de 5 minutos por instalação, licenças anuais e mecanismo de atualização com checkpoint e rollback.
- **Interface em Português (Portugal), English e Español**, mudável em tempo real.
- **Reprodução otimizada**: fila de descodificação limitada, ritmo correto e sem fotogramas antigos após seek; 1080p a ~60 FPS com 100 máscaras nos benchmarks locais.

### Experimentais
- **Pesquisa facial (SFace, Apache 2.0)**: referência por fotografia ou rosto selecionado; candidatos ordenados para revisão humana. A semelhança **não** é prova de identidade.
- **Pesquisa forense visual (Tiny YOLOv3, MIT)**: por objeto, cor estimada de roupa/veículo, horário, zona e duração mínima, sobre um índice SQLite privado.
- **Laboratório Forense de Imagem**: seleção de região, filtros clássicos, fusão multi-frame, comparação antes/depois e relatório técnico com SHA-256.
- **Super-resolução IA local**: Sub-Pixel CNN (Apache 2.0) e modelos Real-ESRGAN opcionais quando os pesos existem localmente (os pesos Real-ESRGAN **não** são redistribuídos).
- **Magic Brush**: segmentação GrabCut guiada por traços, seguimento multi-pista, paragem segura na perda e retoma após correção.

### Limitações conhecidas
- A IA corre em CPU. Providers ONNX de GPU (ROCm/MIGraphX, CUDA/TensorRT) são detetados mas não validados aqui; a aplicação indica sempre o backend realmente usado.
- Rostos muito pequenos ou ocluídos podem escapar; as máscaras manuais estão sempre disponíveis.
- O modelo de matrículas incluído foi treinado com matrículas chinesas e pode ser mais fraco em matrículas PT/UE.
- A super-resolução pode criar detalhes estimados. Nunca é usada para confirmar identidade, ler matrículas ou alterar decisões de anonimização automaticamente.
- Windows: a arquitetura é portável, mas esta build 2.1.7 foi validada só em Linux. O instalador Windows mais recente é o 2.1.6.

## Requisitos

| Categoria | Informação |
| --- | --- |
| Sistemas operativos | Linux x86_64 (testado em Bazzite/Fedora); Windows 11 x64 para o instalador 2.1.6 |
| Arquitetura | x86_64 |
| Processamento | CPU (multi-thread); GPU apenas para codificadores H.264 comprovados por teste real (VA-API/NVENC quando disponíveis) |
| GPU | Aceleração AMD/NVIDIA apenas onde existe backend real; a inferência IA está em CPU |
| Vídeo | Formatos aceites por FFmpeg/FFprobe (validado com MP4 H.264) |
| Exportação | H.264 (libx264; VA-API/NVENC quando testados) |
| Modelos de IA | YuNet, YuNet LPD, UltraFace, BlazeFace, SFace, Sub-Pixel CNN, Tiny YOLOv3 |
| Internet | Não é necessária para processar vídeo; apenas ativação/atualizações |
| Disco | ≈1 GB para a distribuição Linux descomprimida (medido) |
| Memória | Sem mínimo oficial medido; o sistema de desenvolvimento tem 48 GB de RAM |
| Licença | Proprietária, `LicenseRef-proprietary` |

## Downloads

| Plataforma | Versão | Ligação |
| --- | --- | --- |
| Linux x86_64 (completo) | 2.1.7 | [FacePrivacyCCTV-Linux-x86_64-2.1.7.tar.gz](https://github.com/codekiller79/FacePrivacyCCTV-Downloads/releases/download/v2.1.7/FacePrivacyCCTV-Linux-x86_64-2.1.7.tar.gz) |
| Atualização Linux 2.1.6 → 2.1.7 | 2.1.7 | [package-2.1.6-to-2.1.7-linux.zip](https://github.com/codekiller79/FacePrivacyCCTV-Downloads/releases/download/v2.1.7/package-2.1.6-to-2.1.7-linux.zip) |
| Windows 11 x64 | 2.1.6 | [FacePrivacyCCTV-Setup-2.1.6-Windows11-x64.exe](https://github.com/codekiller79/FacePrivacyCCTV-Downloads/releases/download/v2.1.6/FacePrivacyCCTV-Setup-2.1.6-Windows11-x64.exe) |
| Flatpak | 2.1.7 | [faceprivacy.flatpakrepo](https://codekiller79.github.io/FacePrivacyCCTV-Flatpak/faceprivacy.flatpakrepo) |

Todas as releases: <https://github.com/codekiller79/FacePrivacyCCTV-Downloads/releases>

## Instalação

### Linux (nativo)

```bash
# 1. Descarregue o tarball e o SHA256SUMS.txt da release v2.1.7
sha256sum -c SHA256SUMS.txt --ignore-missing
tar -xzf FacePrivacyCCTV-Linux-x86_64-2.1.7.tar.gz -C FacePrivacyCCTV
./FacePrivacyCCTV/FacePrivacyCCTV.bin
```

As atualizações usam o manifesto assinado de cada release; a aplicação cria um checkpoint e pode reverter. Ver [docs/INSTALL-LINUX.md](docs/INSTALL-LINUX.md).

### Windows

Use o instalador 2.1.6 acima em Windows 11 x64. **Ainda não existe uma build Windows 2.1.7 validada.** Ver [docs/INSTALL-WINDOWS.md](docs/INSTALL-WINDOWS.md).

### Flatpak

```bash
flatpak remote-add --user --if-not-exists faceprivacycctv \
  https://codekiller79.github.io/FacePrivacyCCTV-Flatpak/faceprivacy.flatpakrepo
flatpak install --user faceprivacycctv io.github.codekiller79.FacePrivacyCCTV
flatpak update --user io.github.codekiller79.FacePrivacyCCTV
```

Repositório OSTree assinado (GPG) alojado no GitHub Pages. **Não está no Flathub.** Detalhes em [docs/INSTALL-FLATPAK.md](docs/INSTALL-FLATPAK.md).

## Documentação

- [Funcionalidades e estado](docs/FEATURES.md)
- [Instalação em Linux](docs/INSTALL-LINUX.md)
- [Instalação em Windows](docs/INSTALL-WINDOWS.md)
- [Flatpak](docs/INSTALL-FLATPAK.md)
- [Releases](docs/RELEASES.md)
- [FAQ](docs/FAQ.md)
- [Privacidade](docs/PRIVACY.md)

## Privacidade

Todo o vídeo, imagens e inferência de IA ficam na máquina. Sem telemetria. Sem IA na cloud. Declaração completa em [docs/PRIVACY.md](docs/PRIVACY.md).

> O software ajuda a reduzir a exposição de dados pessoais, mas **não** é automaticamente conforme com o RGPD nem garante anonimização perfeita. A apreciação jurídica e a responsabilidade pela utilização são do operador.

## Licença

A aplicação é **proprietária** (`LicenseRef-proprietary`). A utilização exige uma licença do autor. Os componentes e modelos de terceiros mantêm as suas licenças; ver `THIRD_PARTY_LICENSES.md` na distribuição da aplicação.
