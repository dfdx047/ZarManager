<p align="center">
  <img src="img/logo.png" alt="Logo do ZarManager" width="220">
</p>

<p align="center">
  <a href="https://github.com/dfdx047/ZarManager/releases"><img src="https://img.shields.io/github/v/release/dfdx047/ZarManager?style=for-the-badge&color=2ecc71" alt="Release"></a>
  <a href="https://github.com/dfdx047/ZarManager/releases"><img src="https://img.shields.io/github/downloads/dfdx047/ZarManager/total?style=for-the-badge" alt="Downloads"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"></a>
  <a href="https://doc.qt.io/qtforpython-6/"><img src="https://img.shields.io/badge/Qt-PySide6-41CD52?style=for-the-badge&logo=qt&logoColor=white" alt="Qt"></a>
  <a href="https://ko-fi.com/dfdx047"><img src="https://img.shields.io/badge/Ko--fi-Apoiar-29abe0?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>
</p>

<p align="center">
  <a href="README.md">English</a> | <strong>Português (Brasil)</strong> | <a href="README.es.md">Español</a>
</p>

# ZarManager

O ZarManager existe porque uma coleção de backups de jogos raramente está no formato que você realmente precisa. Uma pasta acaba misturando arquivos `.zip`, imagens `.iso`, pacotes divididos de Xbox 360 e pastas soltas de jogos — e transformar tudo isso em algo padronizado, jogável e econômico em espaço normalmente exige dominar meia dúzia de ferramentas de linha de comando, cada uma com seus próprios parâmetros e peculiaridades.

O ZarManager é uma interface desktop multiplataforma para todo esse fluxo. Basta apontar para uma pasta: ele identifica o que cada arquivo realmente é lendo seu cabeçalho (sem confiar cegamente na extensão), calcula a menor cadeia de etapas até o formato de destino e executa o motor adequado em cada passo — 7-Zip, extract-xiso, ZArchive, chdman, DolphinTool, PkgTool.Core ou seus próprios leitores nativos de contêineres do Xbox 360 — em segundo plano, com progresso real, pausa e cancelamento.

## Interface

<p align="center">
  <img src="img/print1.png" alt="Tela Principal do ZarManager" width="49%">
  <img src="img/print2.png" alt="Configurações e Temas do ZarManager" width="49%">
</p>
<p align="center">
  <img src="img/print3.png" alt="Resolução de Problemas e Verificação de Motores" width="49%">
  <img src="img/print4.png" alt="Tela Sobre do ZarManager" width="49%">
</p>

## Recursos

- **Detecção de formato por magic bytes.** O pipeline lê o cabeçalho do arquivo em vez de confiar apenas na extensão — um `.iso` sozinho não indica se o disco é de Xbox, GameCube, Wii ou PS2. Após cada etapa, o resultado é reidentificado, permitindo cadeias automáticas como `zip -> iso -> zar`.
- **Pipeline modular.** Cada motor é uma etapa autorregistrada declarando o que consome e o que produz; o planejador calcula automaticamente a rota mais curta até o formato final.
- **Leitores nativos de contêineres do Xbox 360.** Pacotes STFS (XBLA, DLC, atualizações de título, incluindo tabelas de arquivos em múltiplos blocos) e imagens Games on Demand (GOD/SVOD) são lidos em Python puro — nenhum binário externo para instalar e nada que o antivírus possa colocar em quarentena.
- **Resolução de pastas invólucro.** Pastas aninhadas de contêineres (como `<title_id>/<tipo>/<pacote>`) são resolvidas diretamente para o conteúdo interno, sem confundir pastas de jogos já extraídas que contenham arquivos auxiliares como `AvatarAwards`.
- **Proteção contra caminhos longos no Windows.** Diretórios temporários curtos evitam repetir nomes longos de jogos em pastas aninhadas, e uma verificação prévia de `MAX_PATH` interrompe a etapa antes de desperdiçar disco, exibindo uma mensagem traduzida e clara caso o prefixo ultrapasse o limite do Windows.
- **Lotes transacionais.** Todo trabalho intermediário fica em uma pasta oculta dentro do destino, tornando a entrega final uma movimentação atômica no mesmo sistema de arquivos. Os arquivos originais só são apagados depois que o resultado final está garantido no destino.
- **Cancelamento e pausa reais.** Cancelar interrompe o motor em execução imediatamente; pausar suspende o processo no Linux e no macOS.
- **Lotes em paralelo** com fila única e políticas de colisão seguras entre threads (ignorar, substituir, renomear automaticamente).
- **Quatro temas e três idiomas.** Temas Preto, Branco, Steam e Xbox, tradução completa em **Português (Brasil)**, **English** e **Español** (com detecção automática do idioma do sistema), efeitos sonoros opcionais e opção para reduzir animações.
- **Resolução de problemas integrada.** Ajuda -> Verificar motores confere cada binário incluído, mostra caminho e versão, e permite copiar o diagnóstico ou abrir a pasta de logs com um clique.

## Cadeias Suportadas

| Entrada | Detectado como | Resultado |
|---|---|---|
| `.zip`, `.rar`, `.7z` | Arquivo comprimido | Extraído, reidentificado e encadeado |
| `.iso` de Xbox / Xbox 360 | XDVDFS | Extraído e comprimido em `.zar` |
| Título XBLA, DLC, atualização | Pacote STFS | Extraído nativamente e comprimido em `.zar` |
| Games on Demand (`data0000`, ...) | GOD / SVOD | Reconstruído nativamente, extraído e comprimido em `.zar` |
| Pasta de jogo | Pasta de jogo | `.zar` |
| `.iso` de GameCube / Wii | GameCube / Wii | `.rvz` (via `DolphinTool`) |
| `.iso`, `.cue` / `.gdi` de PS1 / PS2 | ISO9660 / Imagem de CD | `.chd` (via `chdman`) |
| `.pkg` de PS3 / PS4 | Pacote | Extraído e comprimido em `.zar` (via `PkgTool.Core`) |

Todos os motores externos acima acompanham a pasta `bin/` para Windows, Linux e macOS (com exceção do `PkgTool.Core` no macOS, temporariamente ausente devido à validação estrita do codesign). Os contêineres do Xbox 360 (STFS e GOD/SVOD) não exigem nenhum binário externo.

> **Nota:** Dois detalhes técnicos estão documentados em [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). O leitor de **Games on Demand (GOD/SVOD)** valida a geometria pela assinatura do disco e falha explicitamente se não houver correspondência, embora ainda aguarde validação ampla em pacotes de varejo. A extração de **PKG** suporta apenas pacotes fPKG/debug; pacotes comerciais de PS4 são criptografados e estão fora do escopo das ferramentas open-source atuais.

## Instalação

- **Windows** — baixe `ZarManager-vX.Y.Z-Windows.zip` e extraia em qualquer pasta. É uma **distribuição portátil**: `ZarManager.exe` e a pasta `bin` devem permanecer juntos. Se o antivírus remover algum arquivo de `bin`, adicione a pasta inteira às exclusões.
- **Linux** — baixe o `.AppImage`, dê permissão de execução (`chmod +x ZarManager-*.AppImage`) e execute (requer FUSE).
  > **Nota:** Os efeitos sonoros da interface podem ficar silenciosos em alguns builds AppImage no Linux dependendo dos plugins QtMultimedia empacotados; todo o restante do aplicativo funciona normalmente. Veja detalhes técnicos no [CHANGELOG.md](CHANGELOG.md).
- **macOS** — baixe o `.dmg` e arraste `ZarManager.app` para Aplicativos. O Gatekeeper sinaliza binários sem assinatura Apple; remova a quarentena com `xattr -cr /Applications/ZarManager.app`.

As configurações ficam salvas na pasta padrão de usuário (`%APPDATA%`, `~/.config` ou `~/Library/Application Support`). Crie um arquivo vazio chamado `portable.txt` ao lado do executável para manter as configurações na própria pasta do programa.

## Motores e Créditos de Terceiros

O ZarManager atua como interface de fluxo sobre motores open-source de arquivamento. Cada motor é distribuído como um programa separado, mantendo sua própria licença:

- **[extract-xiso](https://github.com/XboxDev/extract-xiso)** — imagens Xbox XDVDFS, por *XboxDev* (BSD-3-Clause).
- **[ZArchive](https://github.com/Exzap/ZArchive)** — formato `.zar` compactado em zstd com acesso aleatório, por *Exzap* / Cemu (MIT).
- **[7-Zip](https://www.7-zip.org/)** — extração de arquivos compactados (LGPL-2.1, com restrição unRAR).
- **[chdman](https://www.mamedev.org/)** (MAME) — compressão CHD para imagens de CD e DVD (GPL-2.0-or-later).
- **[DolphinTool](https://dolphin-emu.org/)** — compressão RVZ para imagens de GameCube e Wii (GPL-2.0-or-later).
- **[PkgTool.Core](https://github.com/maxton/LibOrbisPkg)** (LibOrbisPkg) — extração de `.pkg` de PS3/PS4, por *maxton* (LGPL-3.0).
- **[PySide6](https://doc.qt.io/qtforpython-6/)** — interface desktop Qt 6 (LGPL-3.0).

Os leitores STFS e GOD/SVOD (Xbox 360) são implementados nativamente no próprio ZarManager.

## Contribuidores

Agradecimento a todos que contribuíram com código, traduções, relatos de bugs e sugestões para o ZarManager:

- **[@ajnovillo](https://github.com/ajnovillo)** — correção big-endian da cadeia de tabela de hash STFS ([#3](https://github.com/dfdx047/ZarManager/pull/3)), resolução de pastas invólucro de contêineres ([#4](https://github.com/dfdx047/ZarManager/pull/4)), navegação ao clicar na pílula ativa ([#5](https://github.com/dfdx047/ZarManager/pull/5)), tradução completa em espanhol ([#6](https://github.com/dfdx047/ZarManager/pull/6)), padronização de finais de linha LF nos scripts de teste ([#7](https://github.com/dfdx047/ZarManager/pull/7)), verificação prévia de orçamento `MAX_PATH` no Windows ([#8](https://github.com/dfdx047/ZarManager/pull/8)) e encurtamento dos nomes intermediários de trabalho ([#9](https://github.com/dfdx047/ZarManager/pull/9)).
- **[@schmurtzm](https://github.com/schmurtzm)** — relato e análise das falhas de caminhos longos aninhados na extração XISO ([#11](https://github.com/dfdx047/ZarManager/issues/11)) e sugestões de desempenho do fluxo ([#10](https://github.com/dfdx047/ZarManager/issues/10)).
- **[@Immersion95](https://github.com/Immersion95)** — relato detalhado com logs de falhas de caminhos longos e erros de extração XBLA/STFS ([#12](https://github.com/dfdx047/ZarManager/issues/12)).

## Desenvolvimento

```bash
git clone https://github.com/dfdx047/ZarManager.git
cd ZarManager
pip install -r requirements.txt
python app.py
```

A suíte de testes pode ser executada sem servidor gráfico — o core não possui dependência alguma do Qt, e os testes de fumaça da UI funcionam tanto com PySide6 quanto com `tests/qt_stub`:

```bash
python tests/test_pipeline.py
python tests/test_stfs.py
python tests/test_god.py
python tests/test_path_limits.py
python tests/test_ui_smoke.py
```

Para regenerar os efeitos sonoros da interface, execute `python tools/make_sfx.py`.

## Como Dar Crédito

Se você fizer fork, redistribuir ou reutilizar código do ZarManager (sujeito aos termos não comerciais em [LICENSE](LICENSE)), mantenha [LICENSE](LICENSE) e [NOTICE](NOTICE) intactos e dê crédito a:

- **DFD (dfdx047)** — [https://github.com/dfdx047/ZarManager](https://github.com/dfdx047/ZarManager)

Preserve todos os créditos dos motores e bibliotecas de terceiros listados em [NOTICE](NOTICE).

## Licença

O ZarManager é distribuído sob uma **licença não comercial** — você pode usar, copiar e modificar livremente para fins não comerciais; a venda do software ou de qualquer produto derivado é estritamente proibida. Consulte [LICENSE](LICENSE) para os termos completos.

Os motores empacotados mantêm suas respectivas licenças, listadas acima, em [NOTICE](NOTICE) e na tela Sobre do aplicativo.

> **Desenvolvimento assistido por IA:** concorrência, sincronização de threads no Qt, tratamento de erros, documentação e o pipeline de empacotamento Nuitka foram depurados, refinados e documentados com auxílio de IA.
