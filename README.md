# FacePrivacy CCTV

**Anonimização seletiva de videovigilância com decisão humana obrigatória.**

**Desenvolvido por Marco Serra.**

Aplicação de secretária para Linux (PySide6 + OpenCV + FFmpeg) que deteta rostos em
vídeos CCTV, acompanha-os no tempo e permite ao operador decidir, rosto a rosto,
quem deve ser anonimizado e quem deve permanecer visível. Todo o processamento é
**local**: nenhum vídeo, fotograma ou rosto sai do computador.

![Interface da FacePrivacy CCTV](docs/screenshot.png)

> A imagem acima usa um vídeo sintético de teste com um rosto público (fotografia NASA)
> e uma máscara manual sobre uma zona fictícia. Nenhuma gravação CCTV real foi usada.

---

## 1. O que está implementado

### Vídeo e reprodução
- Importação de MP4, AVI, MOV, MKV, M4V, TS, MTS, MPG (via FFmpeg/FFprobe).
- Metadados reais: resolução, fps, duração, codec, áudio, rotação, VFR.
- Play/Pause, passo de 1 fotograma, salto de 10, velocidades 0,25×/0,5×/1×/2×/4×.
- Salto para timecode (`hh:mm:ss`), timeline com posição exata e timecodes.
- Zoom digital, pan, ajuste à janela e tamanho real.
- Áudio sincronizado quando disponível (silenciado a velocidades diferentes de 1×).
- Descodificação em thread própria: a interface mantém-se responsiva.

### IA local (offline)
- Deteção facial **YuNet ONNX** através de OpenCV DNN (modelo incluído em `resources/models`).
- **Deteção de matrículas** com um segundo motor ONNX independente (YuNet LPD, Apache 2.0).
  Modelo treinado com matrículas chinesas: a precisão em matrículas portuguesas/europeias
  pode ser limitada; o operador pode sempre desenhar máscaras manuais.
- Vários rostos/matrículas por fotograma, análise a resolução configurável, confiança mínima ajustável.
- Tracking temporal por associação geométrica (IoU + distância + escala + velocidade).
  Rostos e matrículas são acompanhados separadamente.
- **Sem reconhecimento biométrico nem OCR**: nunca se lê nem guarda o número da matrícula;
  um elemento que reaparece recebe sempre uma nova trajetória; a união de segmentos é manual.
- Análise cancelável, com progresso, em segundo plano.
- Reanálise de intervalos, revisão de deteções incertas e marcação de lacunas.
- Filtros no painel: Todos, Rostos, Matrículas, estados e baixa confiança.

### Decisão individual e revisão
- Três estados por trajetória: **Anonimizar** (vermelho), **Manter visível** (verde),
  **Por decidir** (amarelo). A IA nunca decide.
- Exportação bloqueada enquanto existir qualquer rosto por decidir.
- Confirmação humana obrigatória antes da exportação final.
- Correção manual: dividir/unir trajetórias, keyframes, máscaras manuais,
  intervalos de revisão, filtros por estado/baixa confiança.

### Anonimização
- Máscara preta opaca, pixelização forte ou desfoque gaussiano intenso.
- Forma retangular ou elíptica, margem de segurança ajustável.
- Keyframes por trajetória e máscaras manuais com intervalo próprio (matrículas, falhas).
- Aplicada aos fotogramas exportados, não apenas à pré-visualização.

### Exportação
- MP4 H.264, áudio preservado/convertido para AAC, metadados removidos por opção.
- `h264_vaapi` na GPU AMD (apenas se um **teste real de codificação e descodificação** passar)
  e `libx264` como alternativa fiável.
- Qualidade alta / equilibrada / ficheiro reduzido / personalizada (CRF/QP).
- Verificação independente do ficheiro final: codec, resolução, duração, áudio,
  número de fotogramas e descodificação completa.
- Os originais nunca são alterados; exporta para pasta separada e nunca substitui a origem.
- Proteção opcional do ficheiro final por password (AES-256-GCM, chave derivada com
  scrypt), com remoção do MP4 não protegido e ferramenta de desencriptação na app.
- Resoluções ímpares são completadas com 1 px de padding (exigência do H.264 4:2:0),
  com aviso ao utilizador.

### Projeto e robustez
- Formato próprio `.fpcctv` (JSON): vídeo de origem, trajetórias, estados, máscaras,
  keyframes, intervalos revistos e configurações de exportação.
- Guardar/abrir/guardar como, backup `.bak` da versão anterior e autosave com recuperação.
- Undo/Redo por snapshots do documento.
- Cancelamento seguro de análise e exportação, com remoção de ficheiros parciais.
- Gestão de erros com mensagens claras (sem falhas silenciosas).

### Demonstração, licenciamento e idiomas
- **Demonstração de 5 minutos por instalação** (300 s acumulados, persistentes entre
  execuções, contados apenas com a aplicação aberta), com avisos aos 60/30/10 s.
- No fim da demonstração: IA, edição e exportação bloqueadas de forma segura;
  guardar o projeto continua permitido e os originais nunca são alterados.
- Ativação offline por serial assinado (`FPC1-…`) ou ficheiro de licença Ed25519,
  com tipos Trial, Personal, Professional, Business e Lifetime.
- **Interface em Português (Portugal), English e Español**, mudável em tempo real em
  Definições → Idioma e guardada para as próximas execuções.

### Extras
- Análise em lote de vários clips: cria um projeto por clip para revisão humana
  (nunca exporta automaticamente).
- Log local mínimo de operações (contagens e parâmetros técnicos; sem imagens,
  nomes ou caminhos), desativável nas preferências.

---

## 2. Requisitos

- Linux (desenvolvido e testado em Bazzite/Fedora, com Wayland e X11).
- Python 3.11 ou superior (testado com Python 3.15).
- FFmpeg e FFprobe no sistema (com `libx264`; `h264_vaapi` opcional).
- Para GPU AMD: `/dev/dri/renderD128`, Mesa VA-API (`vainfo` deve mostrar o driver).

```bash
ffmpeg -version
ffprobe -version
vainfo   # opcional, para confirmar VA-API
```

---

## 3. Instalação

```bash
cd ~/Documents/MeusProgramas/FacePrivacyCCTV
python3 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install -r requirements.txt
```

Nada é instalado globalmente. Para testes:

```bash
.venv/bin/pip install pytest
```

---

## 4. Arranque

```bash
./run.sh                          # equivale a .venv/bin/python -m app.main
./run.sh /caminho/video.mp4        # abre um vídeo
./run.sh /caminho/projeto.fpcctv   # abre um projeto
```

---

## 5. Fluxo de trabalho recomendado

1. **Ficheiro → Abrir vídeo** (Ctrl+O).
2. **Inteligência Artificial → Detetar rostos** (Ctrl+D). A análise corre em segundo
   plano; pode cancelar com «Parar análise».
3. Percorra os rostos no painel direito ou clique diretamente nas caixas do vídeo.
4. Para cada rosto escolha **Anonimizar**, **Manter visível** ou deixe **Por decidir**.
5. Ajuste máscaras em Propriedades (método, forma, margem) e adicione keyframes se
   o tracking falhar.
6. Corrija trajetórias: dividir no fotograma atual, unir segmentos, adicionar
   máscaras manuais em regiões não detetadas.
7. Compare com **Visualização → Vídeo original / Anonimizado / Comparação lado a lado**.
8. **Guardar projeto** (Ctrl+S).
9. **Ficheiro → Exportar vídeo** (Ctrl+E), revise o resumo, confirme a declaração
   humana e exporte.
10. Verifique o relatório da exportação (ou use **Ferramentas → Verificar exportação**).

### Proteção por password

No diálogo de exportação, o grupo «Proteção por password» permite encriptar o ficheiro
final (AES-256-GCM, chave derivada com scrypt). A password tem no mínimo 8 caracteres,
é pedida duas vezes e **nunca é guardada** no projeto nem no disco. Por predefinição, o
MP4 não protegido é apagado depois de a encriptação ser verificada.

O resultado é um ficheiro `.fpcenc` que **não pode ser reproduzido diretamente**:
terá de ser restaurado em **Ferramentas → Desencriptar vídeo protegido** (Ctrl+Shift+E).
Guarde a password num gestor de passwords - não é possível recuperá-la.

> O software ajuda a reduzir a exposição de dados pessoais, mas **não** é
> automaticamente conforme com o RGPD nem garante anonimização perfeita.
> A apreciação jurídica e a responsabilidade pela utilização são do operador.

---

## 6. Interface

- **Centro:** vídeo com zoom/pan; clique num rosto para o selecionar; «Adicionar
  máscara» ativa o modo de desenho de região.
- **Direita (topo):** rostos e trajetórias, filtros e botões de decisão.
- **Direita (fundo):** propriedades da trajetória ou máscara manual selecionada.
- **Fundo:** timeline com trajetórias coloridas pelo estado, intervalos de revisão
  tracejados, keyframes em losango, máscaras manuais em violeta e playhead.
- **Rodapé:** progresso da tarefa, estado da IA e indicador GPU/CPU.

Atalhos principais: `Espaço` reproduzir, `←/→` passo, `Shift+←/→` 10 fotogramas,
`Ctrl+D` detetar, `Ctrl+1/2/3` decisões, `Ctrl+K` keyframe, `Ctrl+M` máscara,
`Ctrl+E` exportar. Lista completa em **Definições → Atalhos de teclado**.

---

## 7. IA local e aceleração

- **Deteção:** YuNet ONNX via OpenCV DNN, em CPU. Não é assumido CUDA numa GPU AMD.
- **Codificação:** VA-API (AMD), NVENC (NVIDIA) ou libx264 (CPU), sempre após um
  teste real de codificação **e** descodificação; fallback automático para CPU.
- **Perfis de desempenho** em Definições → Desempenho: Automático, AMD, NVIDIA, CPU.
  O perfil escolhe o codificador preferido; nunca falha por falta de GPU.
- O botão «Configurar aceleração» mostra a GPU detetada e permite testar os
  codificadores de imediato.

O indicador GPU/CPU do rodapé só mostra «VA-API ✓»/«NVENC ✓» depois de um teste
real; caso contrário apresenta «apenas CPU». A IA continua em CPU enquanto não
existir um provider ONNX Runtime CUDA/ROCm realmente disponível.

---

## 8. Formato de projeto `.fpcctv`

JSON versionado com: referência absoluta ao vídeo (nunca uma cópia), dimensões/fps/
duração, trajetórias (deteções, estado, estilo e forma de máscara, margem,
keyframes, intervalos de revisão), máscaras manuais e configurações de exportação.
Versões futuras mais recentes são recusadas com mensagem clara. O autosave fica em
`~/.local/share/FacePrivacyCCTV/autosave.fpcctv` e é proposto para recuperação no
arranque seguinte.

---

## 9. Arquitetura

```
app/        arranque, preferências, controlador de edição, timecodes, registo
ui/         janela principal, visualizador, timeline, painéis, diálogos, tema
video/      FFprobe, leitura por pipe FFmpeg, thread de reprodução e áudio
ai/         detetor YuNet, tracker temporal, motor de análise, workers Qt
redaction/  máscaras (preta/pixelização/desfoque) e renderer do documento
timeline/   modelo do documento (.fpcctv), keyframes, undo/redo
export/     sondagem real de codificadores, exportador, verificação, worker
project/    guardar/abrir/autosave/recuperação
licensing/  formato de licença Ed25519, verificação offline, ativação e demonstração
i18n/       catálogos de tradução pt-PT/en/es e tradutor de widgets
tests/      testes automatizados (vídeo sintético + rosto público de teste)
resources/  modelo ONNX e ícones
```

Detalhes em [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

---

## 10. Testes

```bash
QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest tests/ -q
```

Os testes cobrem, com vídeo sintético gerado por FFmpeg e um rosto público de teste:

1. Importação/metadados e seek exato.
2. Reprodução/navegação (descodificação, passo, timeline UI).
3. Deteção de rostos real com YuNet.
4. Seleção de apenas um rosto para anonimizar.
5. Preservação de outro rosto visível.
6. Tracking em movimento e cruzamento entre pessoas.
7. Falha de deteção (lacunas e intervalos de revisão).
8. Correção manual (split/merge/keyframes/máscaras).
9. Exportação H.264 (libx264 e VA-API quando disponível) + verificação do ficheiro.
10. Áudio preservado e com duração coerente.
11. Reabertura de projeto e autosave/recuperação.
12. Cancelamento de análise e de exportação sem ficheiros parciais.
13. Originais inalterados (hash antes/depois).

Resultado nesta máquina (Bazzite, Python 3.15, PySide6 6.12.1, OpenCV 5.1, FFmpeg 9.0.2):
**151 testes aprovados**, incluindo codificação VA-API real a 1920×1080, exportação com
resolução ímpar tratada por padding, análise em lote com criação de projetos,
proteção/restauro de exportações por password, integração do segundo motor de
deteção de matrículas, validação de licenças Ed25519 (válidas, expiradas e adulteradas)
e testes da demonstração de 5 minutos (persistência, manipulação trivial do estado,
bloqueio central de edição/análise/exportação) e dos três idiomas.

---

## 11. Limitações conhecidas

- **VFR:** a leitura preserva a ordem dos fotogramas, mas a exportação H.264 por pipe
  usa a taxa média; timestamps individuais de vídeos VFR podem diferir ligeiramente.
  A aplicação avisa quando a origem é VFR.
- **Aceleração de IA:** apenas CPU; ONNX Runtime/ROCm não é incluído porque não foi
  validado neste sistema.
- **Rostos muito pequenos/ocluídos** podem escapar à deteção; use máscaras manuais.
- **Matrículas:** o modelo incluído foi treinado com matrículas chinesas e pode falhar em
  matrículas PT/UE; a correção manual e as máscaras manuais estão sempre disponíveis.
  Não é feito OCR nem armazenamento de números de matrícula.
- **Reidentificação** não é feita por biometria; trajetórias quebradas exigem união manual.
- A análise em lote cria projetos, não exportações (as decisões humanas são obrigatórias).
- Windows: a arquitetura é portável, mas esta versão foi validada apenas em Linux.
- A sincronização de áudio usa QtMultimedia e pode variar com o backend de áudio.

---

## 12. Resolução de problemas

| Sintoma | Verificação |
| --- | --- |
| «ffmpeg não encontrado» | Instale FFmpeg; confirme `which ffmpeg ffprobe`. |
| VA-API não funciona | `vainfo`; permissões de `/dev/dri/renderD128`; grupo `video`/`render`. |
| Sem áudio | Verifique a pista de áudio no FFprobe e o backend de áudio do sistema. |
| Interface lenta com 4K | Aumente a RAM/CPU; reduza a resolução de análise da IA. |
| Exportação falha | Leia o diálogo de erro e o relatório de verificação; teste `libx264`. |

---

## 13. Comercialização e licenças

O código da aplicação não tem ainda uma licença definida pelo titular - deve ser
escolhida antes de qualquer distribuição. Componentes de terceiros: PySide6/Qt
(LGPLv3), OpenCV (Apache 2.0), NumPy (BSD-3), cryptography (Apache 2.0/BSD-3),
FFmpeg (LGPL 2.1+; builds com libx264 ficam GPLv2+), libx264 (GPLv2+ ou licença
comercial), modelos YuNet (MIT) e YuNet LPD (Apache 2.0).

Obrigações e detalhes importantes para distribuição estão em
[`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md). Nesta fase não existe DRM nem
ativação online.

### Licenciamento da aplicação

- Licenças **offline** assinadas com Ed25519; a app contém apenas a chave pública.
- Ativação em **Ajuda → Licença e ativação** por serial `FPC1-…` ou ficheiro.
- Tipos: Trial, Personal, Professional, Business e Lifetime; validade e limite de
  dispositivos constam do payload assinado.
- O License Manager privado (com chave privada cifrada por password) vive num
  projeto separado e nunca é distribuído.
- Limitações offline: sem revogação remota; a validade e a ligação opcional ao
  dispositivo são os controlos disponíveis. Documentadas no README do gestor.
