# Contexto empacotado — TCC II (3-PG + desfolha)

Gerado por ferramentas/empacotar.py. Leia primeiro AGENTS.md (regras) e memoria/contexto_ativo.md.


## AGENTS.md

```markdown
# AGENTS.md — instruções para qualquer IA que trabalhe neste projeto (Claude, ChatGPT/Codex, Gemini, Cursor)

Projeto: TCC II de Bernardo Teixeira de Castro (Engenharia Florestal, UFU). Módulo de desfolha (pragas e doenças)
no modelo ecofisiológico 3-PG (r3PG v0.1.7, 3-PGpjs, porta Python verificada) para eucalipto. Defesa: dez/2026.

## Antes de qualquer coisa
1. Leia `memoria/contexto_ativo.md` (o que está sendo feito agora) e `memoria/progresso.md` (feito × falta).
2. Leia `PASSAGEM_DE_BASTAO.md` se existir (gerado por `python3 ferramentas/gerar_passagem.py`).
3. Revise os efeitos de `ferramentas/pipeline.py` antes de executá-lo. Na implementação atual, toda etapa bem-sucedida exceto `passagem` faz `git add -A`, cria commit e executa `git push origin HEAD:main`, inclusive `verificar`. Não rode o pipeline enquanto esse comportamento existir sem autorização explícita; faça verificações equivalentes diretamente e sem efeitos no Git.

## Regras inegociáveis
- Só dados secundários. NUNCA inventar dado, parâmetro, referência, DOI ou resultado. Sem fonte → escrever que não há.
- Distinguir verificação (código = equações), calibração (ajuste a dados) e validação (dados independentes).
- Todo número do TCC precisa ser recalculável: `auditoria_final/auditar_numeros.py` deve passar após qualquer mudança.
- O módulo original (v2) deve continuar reproduzível: `compensation=None` ⇒ resultados idênticos; testes em `modelo/testes`.
- Escrita: português do Brasil, estilo do TCC I, ABNT, frases claras e voz ativa.
- Tudo o que for entregue vai para o Google Drive, pasta 3-PG, com registro no Diário do TCC II.

## Ao terminar cada etapa
1. Atualize `memoria/contexto_ativo.md`, `memoria/progresso.md` e, se houve escolha, `memoria/decisoes.md`.
2. Rode `python3 ferramentas/gerar_passagem.py` (regenera PASSAGEM_DE_BASTAO.md e CONTEXTO_EMPACOTADO.md com contagem de tokens).
3. Faça commit com mensagem descritiva.

## Mapa
- `modelo/` 3-PG (threepg_pjs.py: v3 com compensação opcional) e testes.
- `experimentos/` matriz de simulações, indicadores, Random Forest, Morris, danos.
- `calibracao/` calibração bayesiana da compensação contra Bertulio et al. (2008).
- `biomas/` solo (SoilGrids + PTF-ZARC) e bioma (IBGE 2024) dos locais novos.
- `clima/power_api/` séries diárias NASA POWER.
- `tcc_docx/` texto (conteudo.js) e gerador do .docx (gerar.js).
- `auditoria_final/` auditoria dos números citados.
- `plataforma/` simulador web Akademia Florestal.
- `memoria/` banco de memória do projeto (padrão "memory bank").
```

## memoria/projeto.md

```markdown
# Projeto (estável)
- Autor: Bernardo Teixeira de Castro (UFU, Eng. Florestal). Orientador: Álvaro Augusto Vieira Soares. Coorientadora: Dra. Gabriela Cristina Costa Silva (UFRB). Banca: não definida (deixar em branco). Defesa: dezembro/2026.
- IC (frase do autor): a iniciação científica, ainda em andamento, foi a base; a partir dela auditamos, aprimoramos e corrigimos; a etapa atual é a calibração.
- Objetivo: estender o 3-PG com desfolha (e outros danos), simular intensidade, frequência e época em vários climas e solos, e quantificar o que pode e o que não pode ser afirmado sobre a validade biológica.
- Drive: pasta 3-PG https://drive.google.com/drive/folders/1GLR5Krx8FoJWjV9NM0OprTmUyA9JQP1L (o link vai no Apêndice B).
- Plataforma: https://claude.ai/artifact/UCFSe9dyzhXKkkNRpibFAc
- O autor trabalha pelo celular.
```

## memoria/contexto_ativo.md

```markdown
# Contexto ativo
- Em 30/11/2026, a suíte completa do modelo e dos experimentos passou em 61 testes, com 1 ignorado porque a referência R não tem hash atual. A saída mensal completa foi regenerada em pasta temporária: 2.408 tratamentos e 221.006 linhas. A auditoria continua em 644/646: faltam a execução r3PG C1–C5 com parâmetros atuais e o hash correspondente. `Rscript` não está instalado; a tentativa de consultar o instalador `winget` foi bloqueada pelo sandbox no executável `C:\Users\pichau\AppData\Local\Microsoft\WindowsApps\winget.exe`. O DOCX final foi regenerado e validado estruturalmente: 18 partes XML, 17 imagens; sem renderizador, não houve conferência visual nem geração de PDF.
- Em 30/11/2026, a auditoria do motor não alterou equações científicas: 49 testes em `modelo/testes/` e 11 em `experimentos/testes/` passaram; a comparação JS–Python passou em 8 cenários (diferença relativa máxima 6,16×10⁻¹⁴); e a comparação Python–VBA foi recalculada em 14 séries (R² mínimo 0,999639; RQEM máximo 0,130316%). A execução anterior de `auditar_numeros.py` aprovou 639/639 itens, mas usou o resumo r3PG antigo e não é considerada auditoria final válida para C1–C5. A saída mensal de 2.408 tratamentos foi gerada somente em pasta temporária (221.006 linhas). O clone oficial r3PG commit `e39bd8e9` está local em `fontes_r3PG/`; os testes exigem `R3PG_SRC` apontando para ele.
- A referência agregada Python–r3PG/R não verifica os parâmetros atuais de C1–C5: a tabela R antiga usava `pFS2`, `gammaF1` e `gammaF0` de Borges, enquanto `experimentos/clones.py` substitui esses parâmetros pelos de Caldeira/TECHS. A comparação A1 foi reproduzida em 75 controles, seis variáveis e 6.375 pares por variável; a diferença relativa máxima foi 5,03×10⁻¹⁵. A tabela de parâmetros R foi corrigida, e as novas saídas do script R registram o MD5 da tabela; testes, estatísticas e auditoria agora rejeitam ou omitem uma comparação integral sem esse hash atual. Não há `Rscript` nesta sessão, portanto C1–C5 permanecem pendentes. Não usar os 23.873 pares históricos como evidência atual integral.
- O ambiente Python global do usuário teve leitura de NumPy negada pelo sandbox; não foi tentado outro caminho para essa instalação. Para concluir os testes, foi usado ambiente virtual temporário em `%TEMP%`, com dependências declaradas, sem editar o motor. A regeneração mensal para auditoria também foi temporária; não foi criado `experimentos/saida/mensal.csv.gz`. Calibração e validação empírica independente não foram reexecutadas nem estabelecidas por esta auditoria.
- Em 30/11/2026, a tela inicial com a marca da Akademia e “Iniciar simulador” foi integrada à `main` pelo PR #15 e publicada no GitHub Pages. O site público usa `main`/`docs` e atualiza quando mudanças chegam à `main`.
- Em 30/11/2026, o tutorial recebeu transição breve do cartão entre passos e pausa visual enquanto o compêndio de Conceitos está aberto por um termo clicável; ao fechar o compêndio, o passo atual reaparece. Respeita `prefers-reduced-motion` e fecha um compêndio previamente aberto ao iniciar o tutorial. `plataforma/fonte2.html` é a fonte; simulador e `docs/index.html` foram reconstruídos. O motor 3-PG não foi alterado. Suíte existente: 8/8 aprovada; prévia local verificou pausa/retomada, prioridade do compêndio, fechar ao iniciar e desativação da animação com movimento reduzido. Estas alterações ainda estão na branch de trabalho, sem integração à `main`.
- A sessão não oferece upload binário do DOCX local ao Google Drive; não houve envio do entregável nem registro no Diário do TCC II. A mudança de auditoria ainda não foi enviada a um PR.
- Em 30/11/2026, a Akademia ganhou uma entrada com marca própria e a ação “Iniciar simulador”; depois do clique, a pessoa escolhe Aprender ou Científico. Configurações e Referências e créditos ficam acessíveis na entrada e durante o uso. As preferências de identidade (cor de destaque, fonte dos títulos, tamanho de texto, densidade e movimento) são locais, persistentes e incluem proteção de contraste; os ajustes visuais existentes foram reunidos no mesmo painel. Autoria/orientação e fontes registradas são exibidas sem criar novas referências. Notion permanece caderno pessoal do autor, fora da interface e sem integração. `plataforma/fonte2.html` é a fonte; `docs/index.html` e o simulador foram reconstruídos. O motor 3-PG não foi alterado. Oito testes Node passaram, scripts inline foram analisados e o detector de interface não encontrou problemas; a prévia móvel confirmou entrada, configurações e referências.
- Em 26/11/2026, a interface principal agora começa por uma escolha entre Aprender e Científico. Ambos usam o mesmo estado de simulação: a entrada abre no 3-PG sem extensões, a desfolha fica numa aba própria e o fluxograma A–D6 é acessível nos dois modos. O modo Científico expõe todos os parâmetros carregados do material selecionado; unidades e proveniência sem mapeamento são identificadas como não mapeadas. A troca de modo não recalcula nem descarta o cenário/resultado, e o tutorial deixou de abrir automaticamente. Fontes: `plataforma/fonte2.html`, `plataforma/curso3pg.js` e `plataforma/cubagem.js`; `docs/index.html` reconstruído. O motor científico não foi alterado.
- Em 26/11/2026, a entrada da academia foi simplificada para graduandos sem experiência em modelagem: o mapa do fluxo do 3-PG é opcional, a trilha A–D6 é apresentada como sequência de aprendizagem, e a desfolha ganhou uma página própria identificada como extensão, sem ser confundida com o núcleo original. O mapa mostra explicações por etapa e mantém o grafo técnico de dependências recolhido. `plataforma/fonte2.html` e `plataforma/curso3pg.js` são as fontes; `docs/index.html` foi reconstruído. Os 7 testes Node passaram, o detector de UI não encontrou problemas e a prévia móvel confirmou a navegação e o módulo de desfolha. O motor científico não foi alterado.
- Em 24/11/2026, o tutorial guiado do simulador recebeu uma máscara escura de tela inteira com uma abertura e contorno sobre o alvo de cada passo. O alvo é centralizado por rolagem, a caixa de explicação muda para o lado oposto ao foco, e a máscara acompanha rolagem/redimensionamento. Respeita movimento reduzido e desaparece ao sair do tutorial; o motor científico e o conteúdo dos passos não foram alterados. Prévia conferida nos passos 1–3 e no fechamento.
- Em 24/11/2026, foi aplicada a revisão visual solicitada para o laboratório: a navegação superior agora quebra em linhas sem rolagem horizontal; os painéis, controles e conteúdo adotam os tons off-white já definidos pela Akademia; e o estado desativado mantém contraste legível. A prévia foi conferida em 690×584: as regiões de navegação não transbordam e o texto desativado tem contraste 4,97:1. Os testes Node continuam em 5/5 e a página foi reconstruída.
- Em 24/11/2026, a Akademia foi ampliada no aplicativo estático existente com um curso/laboratório interativo do 3-PG, sem duplicar o motor: os estágios A–D6 executam `Modelo3PG.run`, com mapa de dependências, equações e referências, exploração de cenários, comparações, testes e exportação de auditoria. A plataforma foi reconstruída em `docs/index.html`; 5 testes Node passaram e a navegação no navegador concluiu D6 com invariantes e determinismo aprovados. O último botão da trilha agora informa “Trilha concluída” e fica desativado. Os testes Python de regressão do modelo não puderam ser executados: o sandbox bloqueou a leitura da instalação global do NumPy; não repetir por caminhos alternativos.
- Em 22/11/2026, foi implementada e executada `experimentos/analise_vpd_rh2m.py`: comparação do VPD padrão com estimativa diária baseada em Tmax/Tmin e RH2M, sem alterar o motor. A análise usa ASWmax local (IND 215, TB 214, IMP 210 mm); IMP fica como diagnóstico (fT=0). O TCC agora explica a função do VPD no 3-PG, a equação alternativa e os resultados de sensibilidade em IND/TB. A auditoria passou em 639/639 itens; os 3 testes direcionados passaram. O DOCX foi regenerado e o validador estrutural local aprovou 18 partes XML e 17 imagens, incluindo o Fluxograma 3 atualizado. Sem `soffice`/LibreOffice, não foi gerado PDF nem conferida a paginação renderizada.
- Em 22/11/2026, aberto o PR #12 com as alterações de texto e fluxogramas: arquitetura, ciclo mensal e cenários foram reorganizados para leitura em página; a redação de VPD e Random Forest foi limitada às evidências versionadas; e a falta de acesso aos dados brutos TECHS 9 e 22 foi explicitada sem solicitar acesso. `PENDENCIAS_FORA_DO_TEXTO.md` foi reduzido a limitações sem tarefas analíticas abertas. Auditoria numérica: 625/625; DOCX estruturalmente íntegro, com 17 imagens, e fluxogramas 1–3 incorporados a 16 cm. Não foi possível atualizar o PDF ou executar o validador oficial. A sessão não tem extensão de Drive; o upload e o registro no Diário não foram realizados.
- Em 22/11/2026, a revisão do DOCX foi corrigida nas seções 4.3, 4.10 e 4.13, e a Figura 4/seção 4.5 foram conferidas com a matriz fatorial de água e fertilidade: 192 cenários, 16 por painel, amplitude de 0,4 p.p. em IND–A1 e 4,1 p.p. em TB–C2. IMP–A1 é diagnóstico (f_T=0), fora da análise principal; a barra de cores inclui seus valores sem truncamento. A auditoria passou em 623/623 itens e o DOCX foi regenerado. Para TB, o modelo usa a série municipal NASA POWER de 2015–2024, sem lacunas; a série meteorológica específica da parcela TECHS 22 (2012–2018) não está disponível publicamente, e não tivemos acesso a ela. Não houve atualização do PDF, validação oficial do DOCX, upload ao Drive ou registro no Diário nesta etapa.
- A finalização foi integrada à `main` pelo PR #5; o PDF entregue tem 28 páginas. A matriz do commit `fde2780` tem 22.752 linhas e 20.856 aptas; os percentuais da Figura 10 são 51,6%/93,2%, 9,1%/27,4% e 0,02%/1,7%. O DOCX passou nas verificações estruturais (integridade ZIP, XML e 12 imagens), mas o validador oficial indicado no script não existe neste ambiente; não se afirma “All validations PASSED!”. A legenda da Figura 9 foi corrigida (seis sítios em cinco biomas, dois no Cerrado). A confirmação empírica por inventários independentes continua pendente. Google Drive/Diário não foram atualizados.
- Em 21/11/2026, o Google Drive foi autenticado para `beteixeira135@gmail.com`. Na pasta `3-PG/08 TCC II versão atual`, o PDF final foi atualizado em `TCC_II_Bernardo_Castro_FINAL_21-11-2026.pdf` (2.282.051 bytes) e o DOCX final foi enviado como `TCC_II_Bernardo_Castro_FINAL_21-11-2026.docx` (3.127.347 bytes). O Diário existente recebeu registro da entrega, da auditoria ampliada e da discrepância r3PG.
- Limitações estruturais avançadas por sensibilidade exploratória: criado `experimentos/sensibilidade_limitacoes.py` e saídas em `experimentos/saida/sensibilidade_limitacoes.csv`. Variação ±10% de γF1 mudou a perda em até 0,95 p.p.; mortalidade de 0 a 15% em até 4,30 p.p. Os oito parâmetros adaptados de E. globulus foram separados entre neutros/structurally inactive e perturbáveis. Isso reduz incerteza de leitura, mas não cria validação empírica nem substitui inventários.
- A validação automatizada ampliada ficou parcialmente bloqueada: o fixture externo `fontes_r3PG/data-raw/data.input.xlsx` não existe nesta sessão e `experimentos/saida/mensal.csv.gz` não está disponível. A sensibilidade das limitações foi compilada e executada; a auditoria cobriu todos os novos números decimais.
- Auditoria numérica de 21/11/2026 (552/552) é histórica: ela leu diretamente `resultado_crosscheck.csv`, cujo parâmetro C1–C5 não foi vinculado à tabela vigente. A implementação atual recalcula os pares a partir das saídas mensais e exige hash de proveniência da saída R; enquanto não houver nova execução em R, a checagem integral C1–C5 deve permanecer pendente.
- A sessão não oferece upload binário do DOCX local ao Google Drive; não houve envio do entregável nem registro no Diário do TCC II. A mudança de auditoria pós-PR ainda não foi enviada; não houve push para `main`.
- Em 21/11/2026, foi criada a skill Claude Code do projeto em `.claude/skills/akademia-tcc/SKILL.md`; `CLAUDE.md` orienta a lê-la antes de tarefas substantivas. A skill inclui evidências reproduzíveis, distinção entre verificação/calibração/validação e salvaguardas de dados e Git. O Claude Code CLI não está disponível nesta máquina; a estrutura foi validada estaticamente. Skill de repositório se aplica ao Claude Code; Claude.ai web/Desktop/Projects exigem habilitação separada.
- A instrução de executar `ferramentas/pipeline.py verificar` foi substituída em `AGENTS.md` e `CLAUDE.md`: o pipeline atualmente faz `git add -A`, commit e push para `HEAD:main` nas etapas bem-sucedidas, exceto `passagem`; não executar sem autorização explícita.
- Em 19/11, a revisão documental foi incorporada a `tcc_docx/conteudo.js`: Rua é precedente, não inovação; a contribuição é avaliar recuperação e perdas persistentes em condições brasileiras, com limites explícitos de transferência. Distinguir recuperação da área foliar, retomada do incremento e déficit de madeira.
- Os ganhos simulados acima do controle não têm causa biológica verificada. Não interpretar a inversão do indicador como benefício hídrico sem conferir fórmula, sinal, denominador e cenários pareados. Pizzi não foi recuperado na fonte primária; seus percentuais não foram incorporados.
- Busca de fontes públicas: Binkley et al. (2017) confirma TECHS 9 em Estrela do Sul (−18,73; −47,92), a cerca de 35 km de Indianópolis, e TECHS 22 em Telêmaco Borba. Portanto, o sítio 9 não fornece observações diretas de Indianópolis. Não localizei séries brutas de inventários para baixar. O artigo apresenta para A1/TECHS 22 produtividade agregada de lenho (34 Mg ha⁻¹ ano⁻¹ entre 24–36 meses) e IAF 3,8 aos 24 meses.
- Benchmark adaptado já calculado para A1/TECHS 22: o modelo produziu 37,06 Mg ha⁻¹ ano⁻¹ de lenho entre 24–36 meses (+9,0% sobre o valor publicado) e IAF 4,89 aos 24 meses, ante 3,8 publicados. A simulação usa clima NASA POWER nas coordenadas municipais e solo TECHS 22; o artigo não permite confirmar se essa observação participou do ajuste A1, então a independência não está demonstrada. A coluna IAF da tabela do TCC é a média simulada de 24–36 meses e não deve ser comparada como erro à observação pontual aos 24 meses. Tratar os dois resultados como benchmark adaptado, não validação.
- Limpeza concluída: versões antigas, snapshots e saídas anteriores foram removidos; o histórico Git mantém a rastreabilidade. O CSV de controles necessário à auditoria foi preservado em `auditoria_final/controles_solo_antes_correcao_dossel.csv`. O protótipo separado `plataforma/talhao_sorteado_3pg.html` foi mantido por oferecer uma interface 3D distinta.
- VS Code preparado com `.vscode/` e `requirements-calibracao.txt`; o ambiente `.venv` foi criado em Python 3.15 e as dependências foram instaladas.
- Reexecutadas com sucesso calibração C5, estimação de γ, validação cruzada interna, auditoria da calibração, testes adicionais, avaliação qualitativa de *E. globulus* e teste independente de Oliveira. Medianas: U = 1,18 (IC90% 1,01–1,34), a = 0,625 (0,225–0,975), γ = 1. A validação cruzada permanece dentro do experimento Bertulio; o teste Oliveira cobre a resposta em outro estudo, não valida persistência de longo prazo.
- VS Code usa `.vscode/` para preparar ambiente, recalcular calibração e executar as suítes. A fonte pública `trotsiuk/r3PG` está clonada na pasta irmã esperada; `experimentos/saida/mensal.csv.gz` foi regenerado localmente (ignorado pelo Git). As suítes do modelo e dos experimentos passaram: 57 testes.
- O validador DOCX oficial referido em `gerar_com_paginas.sh` não está disponível; as verificações estruturais anteriores não substituem a validação oficial.
- Confirmação empírica com inventários TECHS 9 e 22 e dados específicos da parcela permanece uma limitação por falta de acesso; não há pedido de dados em andamento. A associação direta Indianópolis–TECHS 9 foi descartada; os rótulos S5–SA100 continuam sem correspondência verificada.

- Node.js 26.13.1 está instalado em `C:\Program Files\nodejs`; em processos PowerShell novos, incluir essa pasta no `PATH` para executar auditoria e geração do DOCX.

- Em 19/11/2026, a apresentação web voltou a executar: foi declarado `<!doctype html>`, `<html lang="pt-BR">`, UTF-8, `<head>` e `<body>`; o script que remove acentos passou de uma faixa Unicode mal codificada para `\p{M}`; a cena Three.js deixou de usar a propriedade incompatível `flatShading`. O simulador foi reconstruído e recarregado no navegador sem erros de JavaScript. Em um teste visual com desfolha de 95%, aos 24 meses, o talhão desfolhado mostrou W_F = 0,58 t ha^-1 contra 3,84 t ha^-1 no controle e volume = 48,38 m³ ha^-1 contra 55,83 m³ ha^-1 no controle.
- Em 21/11/2026, a versão textual entregue foi sincronizada com a revisão das limitações já feita em `tcc_docx/conteudo.js`: as referências Borzak et al. (2016), Eyles et al. (2009, 2016) e Firmino (2011) foram incorporadas ao texto de 4.14 e/ou à lista de referências; o DOI incorreto de Matrangolo foi corrigido para 10.1590/S0100-204X2010000900003. A redação separa reservas, persistência, sobrevivência, queda de folhada e confirmação empírica sem alterar números ou conclusões.
- Em 21/11/2026, a redação tabular removeu o termo “pulso” das tabelas principais: os calendários passaram a ser chamados ataque isolado, dois ataques e ataques anuais. Os números 5.688 e 20.856 permanecem distintos: o primeiro descreve danos combinados com dois materiais; o segundo, a matriz completa de seis materiais.
- Em 21/11/2026, o simulador deixou de mostrar “pulso/pulsos” nos rótulos visíveis e passou a usar “ataque isolado”, “dois ataques” e “ataques anuais”. `docs/index.html` e os arquivos-fonte foram reconstruídos. O pacote `handoff_claude/PROMPT_CLAUDE.md` recebeu instruções para diagramar o Material e Métodos como infográfico Notelm encadeado.
- Em 21/11/2026, ficou explícito no pacote de handoff que o Claude não deve criar clones Git nem repositórios paralelos: a tarefa deve ser realizada no checkout já disponibilizado pela sessão, preservando o repositório e usando uma branch de trabalho apropriada.
- Em 21/11/2026, foi preparado `handoff_claude/FLUXOGRAMAS_METODOS.md` com cinco fluxogramas do Material e Métodos e uma tabela de usos permitidos das referências. Os diagramas distinguem verificação, calibração, validação cruzada interna, comparação bibliográfica e confirmação empírica pendente.
- Em 21/11/2026, os cinco fluxogramas foram renderizados com Mermaid CLI para arquivos PNG e SVG em `handoff_claude/diagramas/`, acompanhados das fontes `.mmd`. As imagens foram conferidas visualmente e registradas no arquivo de handoff.
- Em 21/11/2026, o texto de verificação foi corrigido com o resumo direto então disponível (23.873 pares); em 30/11/2026, a alegação foi revista porque o resumo não comprova parâmetros atuais para C1–C5. O TCC agora relata somente os 75 controles A1 reproduzidos e identifica a nova comparação integral como pendente.
- Em 21/11/2026, os cinco fluxogramas do Material e Métodos foram incorporados ao texto do TCC e embutidos no DOCX nas seções 3.1, 3.4, 3.5 e 3.6. Arquitetura geral e ciclo mensal explicam o processo; cenários mostram intensidade, época e frequência; calibração/evidências separa verificação, validação cruzada interna e comparação adaptada; a escada de interpretação termina em confirmação empírica pendente. O DOCX final contém 17 imagens e o PDF 33 páginas. Auditoria numérica: 552/552 itens.
- Em 21/11/2026, o Fluxograma 2 foi convertido de ciclo vertical para leitura horizontal com três módulos: entradas, processo mensal e atualização/saída. Fonte PNG/SVG e `.mmd` foram atualizados, o DOCX foi regenerado e o PDF ficou com 31 páginas. A página 9 contém o diagrama completo e legível na largura da página; o DOCX contém 17 imagens e uma das mídias incorporadas corresponde exatamente ao PNG novo. Auditoria numérica: 552/552 itens.
- Em 22/11/2026, foi criado `.venv` local no worktree e instalado `python-docx`, NumPy, pandas e SciPy para executar a auditoria e regenerar o DOCX sem dependências do perfil global. A auditoria confirmou 552/552 itens. `entregavel_final/TCC_II_Bernardo_Castro_FINAL.docx` foi regenerado a partir de `gerar_tcc_ufu.py`; o ZIP passou na integridade, o documento abriu com 359 parágrafos, 5 tabelas, 2 seções e 17 imagens.
```

## memoria/progresso.md

```markdown
# Progresso
## Feito
- Em 30/11/2026, a suíte completa do modelo e dos experimentos passou em 61 testes, com 1 ignorado porque a referência R não tem hash atual. A saída mensal completa foi regenerada em pasta temporária (2.408 tratamentos/221.006 linhas), sem alterar as saídas rastreadas. A auditoria permanece em 644/646 porque `Rscript` não está instalado; a tentativa de consultar o instalador `winget` foi bloqueada pelo sandbox no executável `C:\Users\pichau\AppData\Local\Microsoft\WindowsApps\winget.exe`. DOCX regenerado e validado estruturalmente (18 partes XML e 17 imagens); sem renderizador, não houve PDF nem inspeção visual.
- Em 30/11/2026, conferido o motor sem alterações de equações: 49/49 testes Python do modelo e 11/11 testes dos experimentos passaram. A comparação JS–Python passou em oito cenários (diferença relativa máxima 6,16×10⁻¹⁴); a comparação Python–VBA foi refeita nas 14 séries (12 com R² definido) e manteve os critérios: R² mínimo 0,999639 e RQEM máximo 0,130316%. A auditoria anterior recalculou 639 itens, mas sua checagem r3PG usou uma referência sem proveniência dos parâmetros C1–C5; por isso, o resultado 639/639 não é considerado auditoria final atual. A entrada mensal foi gerada para 2.408 tratamentos/221.006 linhas em pasta temporária.
- Obtidos os fixtures oficiais de `trotsiuk/r3PG` no commit `e39bd8e9`. A comparação A1 foi reproduzida para 75 controles, seis variáveis e 6.375 pares por variável, com diferença relativa máxima 5,03×10⁻¹⁵. A tabela R foi atualizada para os valores TECHS de `pFS2`, `gammaF1` e `gammaF0` em C1–C5; o script R agora registra o MD5 da tabela de parâmetros. Teste, estatísticas e auditoria não aceitam a referência integral sem hash atual; C1–C5 continuam pendentes porque não há `Rscript` nesta sessão.
- Em 30/11/2026, GitHub Pages público habilitado para o repositório, com origem `main`/`docs` e HTTPS obrigatório. Após o PR #15, a tela inicial com a marca e “Iniciar simulador” foi publicada; alterações em `docs/` chegam ao site após integração a `main`.
- Em 30/11/2026, o tutorial ganhou transição de 190 ms no cartão ao mudar de etapa, usando Web Animations API e respeitando `prefers-reduced-motion`; a área de foco continua acompanhando a rolagem suave do alvo. Ao abrir um conceito ligado dentro do tutorial, o tutorial pausa visualmente e o compêndio recebe prioridade; fechar o compêndio retoma o mesmo passo. Iniciar o tutorial também fecha um compêndio aberto. O simulador e `docs/index.html` foram reconstruídos. 8/8 testes da suíte passaram; a prévia local confirmou o fluxo e o ramo sem animação para movimento reduzido. O motor científico não foi alterado. As alterações ainda não foram integradas à `main`.
- Em 30/11/2026, a tela inicial passou a apresentar a identidade da Akademia e “Iniciar simulador”, que abre a escolha Aprender/Científico. O painel único de Configurações, disponível antes e depois do início, reúne preferências de cor (paletas e cor própria com contraste mínimo), fonte dos títulos, tamanho do texto, densidade, movimento reduzido e ajustes visuais da simulação; as preferências de interface são salvas localmente. Referências e créditos traz autoria, orientação, coorientação e fontes existentes no catálogo do modelo. Notion foi mantido como caderno pessoal, sem incorporar à aplicação. Simulador e GitHub Pages foram reconstruídos; 8/8 testes Node, análise sintática dos scripts gerados, `git diff --check` e detector de interface passaram. Prévia confirmou início, persistência de preferências, bloqueio de cor com baixo contraste, restauração do padrão e modal de referências. Motor científico preservado.
- Em 26/11/2026, implementada a tela inicial com os modos Aprender e Científico; os dois mantêm o mesmo cenário e resultado ao alternar. O estado inicial executa o 3-PG sem dano e a desfolha/outros danos ficam atrás da aba própria. O fluxograma A–D6 conectado explica cada etapa, lista equações registradas e indica pendências de mapeamento; o ramo de desfolha não aparece no núcleo. O modo Científico lista todos os parâmetros do material (82 no A1), marcando metadados não mapeados sem inferir unidade ou fonte. Tutorial automático removido. Motor preservado. Build da plataforma concluído, 8 testes Node passaram, scripts inline gerados foram analisados sintaticamente e a prévia confirmou a tela inicial, a tabela de 82 parâmetros, o fluxo e a preservação do resultado ao alternar o modo.
- Em 26/11/2026, a academia passou a abrir com uma orientação curta para iniciantes, mantendo o mapa do fluxo como guia extra e recolhendo o catálogo modular até a pessoa pedir para vê-lo. O mapa apresenta os módulos A–D6 em sequência, com explicações e equações, e deixa o grafo técnico recolhido. A desfolha está em um módulo independente, com equação, entradas, saídas, escopo e proveniência; continua marcada como extensão opcional, fora do núcleo original do 3-PG. A interface e a página de GitHub Pages foram reconstruídas; os 7 testes Node passaram, a prévia móvel foi conferida e o detector não apontou problemas. O motor científico permaneceu intacto.
- Em 24/11/2026, o tutorial guiado ganhou uma máscara que escurece a tela e deixa o componente da etapa em destaque, com contorno dourado e reposicionamento automático da caixa de instrução para reduzir sobreposição. A máscara acompanha rolagem e redimensionamento, respeita `prefers-reduced-motion` e é removida ao sair. Na prévia, os passos 1–3 destacaram seus alvos e o botão “Sair” encerrou o foco sem resíduo. Build e parsing dos scripts passaram; os 5 testes Node passaram.
- Em 24/11/2026, revisão visual do laboratório conforme a captura: removida a barra de rolagem horizontal da navegação por quebra responsiva das abas; o tema escuro do curso foi substituído por tons off-white consistentes com a página; estados desativados preservam contraste. Conferido no navegador a 690×584; contraste do texto de módulos futuros desativados: 4,97:1. Build, parsing de scripts, `git diff --check` e os 5 testes Node passaram.
- Em 24/11/2026, a plataforma Akademia foi evoluída para um curso/laboratório 3-PG integrado à aplicação estática existente, reutilizando `Modelo3PG.run`. Foram incluídos estágios pedagógicos A–D6, mapa científico, navegação por equações e referências, exploração/comparação de cenários, tutor, testes e pacote de auditoria; `docs/index.html` foi regenerado. `node --test plataforma/testes/curso3pg.test.js` passou (5/5), a sintaxe JS/Python e `git diff --check` passaram, e o navegador concluiu D6 com invariantes/determinismo aprovados. A navegação final informa “Trilha concluída” e desativa o botão sem destino. A regressão Python do motor ficou bloqueada pelo sandbox ao acessar o NumPy global; não foi repetida por outra ferramenta/caminho.
- Em 22/11/2026, foi criado `experimentos/analise_vpd_rh2m.py` e a função mensal alternativa em `experimentos/clima.py`. A comparação usa os valores locais de ASWmax, mantém intactas as equações do 3-PG e classifica IMP como diagnóstico. O TCC explica o papel do VPD, o uso de RH2M como análise de sensibilidade e os resultados simulados em IND/TB; a auditoria passou em 639/639 e os 3 testes direcionados passaram. O DOCX foi regenerado, validado estruturalmente (18 partes XML, 17 imagens) e contém o Fluxograma 3 novo; o teste negativo do validador rejeitou a contagem errada de imagens. PDF/renderização indisponíveis sem LibreOffice/soffice.
- Em 22/11/2026, o PR #12 foi aberto com a atualização do texto: fluxogramas de arquitetura, ciclo mensal e cenários reestruturados e ampliados no DOCX; evidências de Random Forest e VPD descritas sem causalidade não demonstrada; falta de acesso aos inventários brutos TECHS 9 e 22 registrada sem solicitação de dados. A auditoria passou em 625/625 itens; o DOCX passou na integridade ZIP/XML, contém 17 imagens e insere os três fluxogramas a 16 cm. PDF e validação oficial não foram executados por ausência das ferramentas. O upload ao Drive e o registro no Diário não foram realizados.
- Em 22/11/2026, corrigida a revisão do DOCX com base na matriz versionada e nos scripts do repositório: 4.13 descreve a conversão mensal de Matrangolo; 4.10 explica os denominadores; 4.3 identifica o conjunto comum apto e os ganhos. A Figura 4/seção 4.5 foram conferidas com 192 cenários, 16 por painel; amplitude de 0,4 p.p. em IND–A1 e 4,1 p.p. em TB–C2. IMP–A1 é diagnóstico, e a escala foi ajustada para não truncar seus valores. A auditoria numérica passou em 623/623 itens; o DOCX foi regenerado e conferido estruturalmente. Sem renderizador, paginação do sumário e PDF não foram atualizados. A série municipal NASA POWER de TB cobre 2015–2024; a série específica da parcela TECHS 22 (2012–2018) não está disponível publicamente e não tivemos acesso a ela. Google Drive e Diário não foram atualizados nesta etapa.
- Em 21/11/2026, renderizados cinco fluxogramas reais do Material e Métodos em PNG e SVG: arquitetura geral, ciclo mensal, cenários, calibração/evidências e escada de interpretação. Fontes Mermaid preservadas em `handoff_claude/diagramas/` e a lista vinculada em `handoff_claude/FLUXOGRAMAS_METODOS.md`.
- Em 21/11/2026, criado o pacote `handoff_claude/FLUXOGRAMAS_METODOS.md`: arquitetura geral, ciclo mensal do 3-PG, cenários de ataque, calibração/evidências e escada de interpretação. Incluída tabela que condiciona o uso das referências a comparação, benchmark ou limite do estudo.
- Em 21/11/2026, registrado no handoff e nas decisões que o Claude não precisa criar clones Git nem repositórios paralelos; ele deve usar o checkout já disponibilizado pela sessão.
- Em 21/11/2026, removidos os rótulos visíveis “pulso/pulsos” do simulador: fonte principal, conceitos, dados das tabelas e protótipo 3D passaram a usar “ataque isolado”, “dois ataques” e “ataques anuais”. `docs/index.html` foi reconstruído por `plataforma/construir.py`.
- Em 21/11/2026, `handoff_claude/PROMPT_CLAUDE.md` recebeu uma seção dedicada ao infográfico Notelm do Material e Métodos, com encadeamento objetivo → entradas → 3-PG → desfolha → cenários → calibração → simulações → metamodelo → indicadores → interpretação e distinções entre verificação, calibração, validação cruzada e confirmação empírica.
- Em 21/11/2026, substituídas em `tcc_docx/gerar.js`, no gerador de dados das tabelas e no JSON das tabelas as expressões “pulso único”, “dois pulsos” e “pulsos anuais” por “ataque isolado”, “dois ataques” e “ataques anuais”. Conferidos os arquivos JS e o JSON; não restou a palavra “pulso” nas fontes do TCC e a sintaxe passou em `node --check`.
- Em 21/11/2026, sincronizada a versão textual `entregavel_final/TCC_TEXTO_FINAL.md` com as nove referências já revisadas em `tcc_docx/conteudo.js`, corrigido o DOI de Matrangolo e adicionadas Borzak e Eyles às referências textuais. `conferir_referencias.js` confirmou 0 referências sem citação no objeto JavaScript; `conferir_texto_auditoria.js` confirmou 117 números decimais cobertos e 0 sem item. A auditoria numérica executada no ambiente disponível confirmou 551/552 itens e manteve a divergência RQEM r3PG como falha real.
- Revisão final integrada à `main` pelo PR #5. DOCX/PDF regenerados; PDF com 28 páginas. Matriz de seis materiais: 22.752 linhas, 20.856 aptas, 10.428 por versão. Percentuais da Figura 10 (original/calibrada): folhagem 51,6%/93,2%; NPP 9,1%/27,4%; volume 0,02%/1,7%. Figuras 1, 2, 3, 7, 9 e 10 conferidas; legenda da Figura 9 corrigida para seis sítios em cinco biomas. Em `TCC_TEXTO_FINAL.md`, `5.688` = 0, `Lagartas` = 0 e a legenda da Figura 10 cita 20.856 cenários. O DOCX passou verificações estruturais, mas o validador oficial indicado não está disponível; não se afirma “All validations PASSED!”. Google Drive e Diário não atualizados.
- Em 21/11/2026, o auditor passou a usar `experimentos/r_check/resultado_crosscheck.csv` e registrou 552/552 checagens. Em 30/11/2026, verificou-se que essa checagem aceitava um resumo sem proveniência dos parâmetros C1–C5; o resultado agregado foi então reclassificado como histórico, e o TCC passou a relatar somente a comparação A1 reproduzida.
- Google Drive autorizado em 21/11/2026 para `beteixeira135@gmail.com`. PDF atual atualizado e DOCX atual enviado à pasta `3-PG/08 TCC II versão atual`; ambos confirmados com tamanho e link no Drive. Registro atualizado no Diário do TCC II.
- Criada sensibilidade das limitações sem alterar o motor: ±10% em parâmetros adaptados de E. globulus, perda de folhada e mortalidade 0–15%. A análise quantificou amplitudes máximas de 0,95 p.p. para γF1 e 4,30 p.p. para mortalidade em IMP. kF, mF e MinCond são neutros/desligados na configuração testada. O TCC foi atualizado para distinguir esse exercício numérico de validação empírica.
- Validação ampliada parcialmente bloqueada por arquivos externos/saídas locais ausentes: `fontes_r3PG/data-raw/data.input.xlsx` e `experimentos/saida/mensal.csv.gz`. Compilação e execução da nova sensibilidade passaram; 117 números decimais do texto têm item na auditoria, restando apenas a divergência r3PG registrada.
- Criada a skill Claude Code versionada `.claude/skills/akademia-tcc/SKILL.md` e ligada ao `CLAUDE.md` para leitura em tarefas substantivas. `AGENTS.md` e `CLAUDE.md` agora alertam que o pipeline pode publicar em `main`.
- Verificados frontmatter e caminhos da skill e `git diff --check`. Não foi possível testá-la em uma sessão Claude Code porque o executável não está disponível. A passagem e o contexto empacotado foram regenerados com o Python isolado da sessão; o alias do sistema `python3` permanece indisponível.
- Revisão documental de recuperação, persistência, interpretação dos ganhos simulados e limites de transferência incorporada em `tcc_docx/conteudo.js`.
- Simulador Akademia: interface e módulos atuais preservados; diferença máxima JS–Python registrada em `1,60075e-13`, abaixo do limite do comparador (`1e-9`).
- Fixture da auditoria numérica movido para `auditoria_final/controles_solo_antes_correcao_dossel.csv`; caminho da auditoria atualizado.
- Removidos snapshots do TCC, versões antigas de fontes e modelos, protótipos da plataforma substituídos e saídas antigas de experimentos/calibração. O histórico Git preserva versões anteriores; o protótipo 3D `plataforma/talhao_sorteado_3pg.html` foi mantido por ser uma interface distinta.
- `py -3 plataforma/construir.py` concluiu; a página `plataforma/docs/index.html` foi reconstruída. `git diff --check` e `git diff --cached --check` passaram.
- Workspace VS Code configurado em `.vscode/`, dependências da calibração fixadas em `requirements-calibracao.txt` e ambiente `.venv` instalado.
- Reexecutada a calibração atual: U mediana 1,18 (IC90% 1,01–1,34), a mediana 0,625 (0,225–0,975), γ = 1. LOO no mesmo experimento: RQEM 15,72 → 4,31 p.p.; teste entre materiais no mesmo estudo: C5→A1 19,08 → 8,41 e A1→C5 13,01 → 4,30 p.p. Teste independente Oliveira: perda de volume observada 35,4%, mediana calibrada 33,0% (IC90% 28,1–45,8%).
- A fonte pública r3PG foi clonada na pasta irmã esperada; a matriz mensal foi regenerada localmente. Suítes do modelo e dos experimentos: 57 testes aprovados.
- Busca documental pública confirmou os locais TECHS 9 (Estrela do Sul; aproximadamente 35 km de Indianópolis) e 22 (Telêmaco Borba). Binkley et al. (2017) fornece metadados de sítio e resultados agregados de meia rotação, mas não localizei os inventários brutos para download na página do IPEF nem nas buscas em repositórios consultados. Site 9 é apenas referência próxima para Indianópolis, não validação direta.
- Benchmark adaptado executado para A1 no TECHS 22 com as saídas sem desfolha já calculadas: incremento de lenho simulado 37,06 contra 34 Mg ha⁻¹ ano⁻¹ publicado (+9,0%); IAF simulado aos 24 meses 4,89 contra 3,8 publicado. A segunda comparação é pontual aos 24 meses; a tabela do TCC reporta média simulada de 24–36 meses. Clima municipal e solo do sítio são usados; sobreposição com dados de ajuste A1 não confirmada, portanto não é validação independente.
- As alterações pós-integração na auditoria estão locais na branch `finalizacao-claude`; ainda não foram publicadas em novo PR.
- Em 19/11/2026, corrigidos UTF-8, estrutura HTML e um erro de expressão regular que impedia a execução dos scripts da página. Corrigida também uma propriedade de material incompatível na cena Three.js. `plataforma/construir.py` regenerou o simulador e `docs/index.html`; o navegador abriu a cena 3D, confirmou `charset=UTF-8`, `lang=pt-BR`, `R` e `renderer` ativos e não registrou erro de JavaScript. A desfolha visual passou a ser refletida diretamente por folhas menores e o evento mensal, em conjunto com os números do modelo.

## Falta
1. Regerar o crosscheck do r3PG original para C1–C5 com os parâmetros atuais (`pFS2`, `gammaF1` e `gammaF0` corrigidos), quando houver R/r3PG executável; não usar o resumo histórico de 23.873 pares como verificação integral atual.
2. Confirmar quais observações TECHS entraram no ajuste A1 e avaliar por variável somente se dados independentes se tornarem acessíveis. Não há pedido de dados em andamento; o benchmark agregado do TECHS 22 não constitui reprodução estrita nem validação empírica.
3. A validação completa do esquema OOXML e a inspeção visual após renderização não foram executadas nesta sessão. `validar_docx.py` verificou estrutura e relações internas; o DOCX atual tem 18 partes XML e 17 imagens. Não há LibreOffice/soffice para gerar o PDF.
4. Enviar o DOCX atualizado ao Google Drive e registrar a etapa no Diário; a sessão não oferece upload binário de arquivo local.

- Em 21/11/2026, fechada nesta sessão a correção da alegação r3PG: auditor ajustado ao crosscheck direto, 552/552 checagens aprovadas e uma única pendência de reexecução do R. Nenhum arquivo foi enviado ao Google Drive ou registrado no Diário nesta sessão.
- Em 21/11/2026, incorporados ao `TCC_TEXTO_FINAL.md` e ao DOCX final os fluxogramas 1–5 dos diagramas em `handoff_claude/diagramas/`. O PDF foi regenerado em 33 páginas. Verificação estrutural confirmou cinco legendas dos fluxogramas e 17 imagens no DOCX; `git diff --check` passou e a auditoria numérica confirmou 552/552 itens.
- Em 21/11/2026, o Fluxograma 2 foi fechado em leitura horizontal, com três módulos encadeados. `02-ciclo-mensal.mmd`, `.png` e `.svg` foram atualizados; o DOCX foi regenerado sem cortes e o PDF foi convertido com 31 páginas. Inspeção visual da página 9 confirmou o diagrama completo; o arquivo DOCX possui 17 imagens e contém o novo PNG por SHA-256 equivalente. A reorganização do Drive continua pendente de confirmação por postcondição.
- Em 22/11/2026, a auditoria numérica foi executada no ambiente virtual local e aprovou 552/552 itens. O DOCX final foi regenerado em `entregavel_final/TCC_II_Bernardo_Castro_FINAL.docx`, com integridade ZIP confirmada e 17 imagens incorporadas. Não houve regeneração de PDF nesta etapa e não houve upload ao Google Drive nem registro no Diário.
```

## memoria/decisoes.md

```markdown
# Registro de decisões (mais recente no fim)
- 30/10: ampliar de Indianópolis para 3 locais; solo local do TECHS onde houver; FR em níveis ordinais.
- 31/10: incluir outros danos (eficiência, mortalidade) com fontes.
- 31/10: plataforma acessível a não especialistas (conceitos, modo explicar, cubagem, taper com Souza et al., 2016).
- 31/10: fazer calibração de verdade ("trabalhoso, defendo fácil"): compensação v3 calibrada contra Bertulio et al. (2008), urograndis (C5); teste com urocam (A1).
- 31/10: um local por bioma onde há eucalipto: Almeirim-PA (Amazônia), Araripina-PE (Caatinga), Eldorado do Sul-RS (Pampa); Pantanal excluído (sem plantio comercial; 3-PG não representa alagamento). Imperatriz é Cerrado (IBGE 2024).
- 31/10: mecanizar o ambiente: AGENTS.md, banco de memória, pipeline único e passagem de bastão gerada automaticamente; GitHub como fonte da verdade quando a conta for conectada.
- 31/10: Missão 07 — auditoria integrada. Parecer B. Recomendação aos orientadores: discutir γ (literatura indica ≈ 1) e o domínio de uso (sem desfolha total no 1º ano).
- 31/10: diferenciar a plataforma do 3PG.d (Rua et al., 2020) sem alegar pioneirismo: incerteza propagada, compensação calibrada, outros danos, perda por produto e domínio de validade explícito. A comparação usa só a descrição pública do 3PG.d.
- 31/10: comprovar com validação cruzada: LOO (k=5) e por clone (k=2) na calibração (dado real, mesmo experimento) e k-fold do metamodelo no espaço de possibilidades (mede regularidade do modelo, não acerto em campo).
- 01/11: o autor pediu um TCC realista: corpo enxuto (~19 p.), detalhes nos apêndices e no pacote; nenhum resultado removido do trabalho, só do corpo.
- 01/11: TCC para qualquer leitor entender; gráficos no TCC, tabelas densas replicadas no 'Material do TCC' da Akademia; quadros com QR code levam à plataforma. Sem apêndice de plataforma nem de resultados complementares.
- 02/11: γ deixa de ser escolha (0,5) e passa a ser calibrado com experimento independente (Quentin et al., 2011): γ = 1; U e a recalibrados com γ fixo. Oliveira et al. (2014) usado só como teste independente, nunca no ajuste. Krause 2025 e Kautz 2018 fora da tabela de precedentes (conteúdo não conferido).
- 02/11 (tarde): cascata "sem falhas escondidas". (1) Dossel dos clones de Borges corrigido: γF1, γF0 e pFS2 trocados pelos da TECHS (Caldeira et al., 2020a), porque os de Borges davam IAF 8–11 contra 3,0–3,8 medidos; TCC_DOSSEL=borges reproduz a versão anterior. (2) U só no mês do ataque (u_meses = 1; Turnbull et al., 2007; Quentin et al., 2012): as regras testadas deram ajuste equivalente, escolhida a sustentada pela fisiologia; em desfolha total o U não é identificado e vem da faixa da literatura. (3) Matriz principal fixada nos 3 locais (SITIOS_MATRIZ), pois passara a ler os 6 locais. (4) Tabelas completas geradas dos resultados (tcc_docx/tabelas_dados.py), sem números digitados. (5) Auditoria numérica com fixture reproduzível; o controle anterior à correção do dossel foi movido para `auditoria_final/controles_solo_antes_correcao_dossel.csv`. (6) Pipeline com todas as etapas (calibração completa, biomas, possibilidades, tabelas, plataforma).
- 19/11: repetição de desfolhas não será apresentada como inovação frente a Rua et al. (2020); a contribuição é avaliar recuperação e perdas persistentes em condições brasileiras, com limites explícitos de transferência entre materiais. Recuperação da área foliar, retomada do incremento e déficit de madeira são dimensões diferentes. Perda negativa significa apenas resultado simulado acima do controle segundo a fórmula pareada; não atribuir causa hídrica sem evidência. Não importar percentuais de Pizzi até recuperar e conferir a fonte primária. Binkley et al. (2017) localiza TECHS 9 em Estrela do Sul, a cerca de 35 km de Indianópolis, e TECHS 22 em Telêmaco Borba; não tratar Indianópolis como sítio TECHS 9. Os rótulos S5–SA100 seguem sem correspondência verificada.
- 19/11: preparar execução no VS Code com `.venv` e tarefas que chamam diretamente os scripts de calibração. Não usar `ferramentas/pipeline.py` para essas tarefas: ele faz commit e tenta enviar `HEAD:main`. A calibração LOO e por material é validação cruzada no mesmo experimento; Oliveira et al. (2014) é o teste em estudo independente disponível, limitado ao horizonte observado.
- 19/11: não tratar Indianópolis como TECHS 9. Binkley et al. (2017) localiza o sítio 9 em Estrela do Sul, a ~35 km; o valor de solo é uma referência próxima. O resultado agregado de A1/TECHS 22 pode ser usado como benchmark adaptado, com diferenças de clima/coordenadas e sem independência demonstrada em relação ao ajuste A1; não chamar de validação empírica. A IAF publicada é aos 24 meses e não é diretamente comparável à média simulada de 24–36 meses. Solicitar dados e metadados para avaliação por variável.
- 19/11/2026: manter `plataforma/fonte2.html` como fonte única de estrutura/visualização e `plataforma/construir.py` para regenerar o simulador e `docs/index.html`. Corrigir problemas de codificação e execução na fonte, não só nos arquivos gerados. Na cena 3D, a copa do talhão desfolhado deve diminuir pela biomassa foliar mensal do modelo e o dano deve marcar também a passagem dos eventos; o resultado visual é ilustrativo e não substitui as métricas científicas.
- 21/11/2026: adotar formato híbrido para a orientação do Claude no Akademia: skill Claude Code de projeto para procedimentos aprofundados e referência obrigatória no `CLAUDE.md` para tarefas substantivas. O `AGENTS.md` e o `CLAUDE.md` avisam que o pipeline pode commitar e enviar `HEAD:main`; não o executar sem autorização explícita. A skill versionada não se aplica automaticamente ao Claude.ai web/Desktop/Projects.
- Auditoria pós-PR: não truncar RQEM/R² para transformar limites em igualdade; registrar a divergência r3PG como falha real até investigar sua origem. Não alterar o modelo para fazer o auditor passar.
- Entrega ao Google Drive em 21/11/2026: preservar o PDF existente pelo mesmo ID, atualizando o conteúdo local atual, e enviar o DOCX atual como arquivo novo datado. Registrar links e limitações no Diário do TCC II.
- Limitações: não substituir dados de campo por sensibilidades; usar perturbações ±10% apenas como exercícios exploratórios de robustez e manter 4.15 explícita como condições para confirmação empírica futura.
- 21/11/2026: integrar as nove referências ao texto por fatos verificáveis e sem chamar comparações bibliográficas de validação. Matrangolo, Oliveira e o benchmark TECHS permanecem comparações adaptadas; Caldeira valida crescimento sem desfolha; reservas, lignotúber, queda de folhada e persistência plural anual são tratadas como limites ou dados de espécies/sítios não equivalentes.
- 21/11/2026: usar linguagem direta para os calendários de desfolha nas tabelas e legendas. “Ataque isolado” substitui “pulso único”, “dois ataques” substitui “dois pulsos” e “ataques anuais” substitui “pulsos anuais”.
- 21/11/2026: o Material e Métodos do TCC terá instrução específica para o Claude construir uma explicação em formato de infográfico Notelm: encadeamento visual objetivo → dados e locais → 3-PG → desfolha → cenários → calibração → simulações → metamodelo → indicadores → interpretação. O simulador não deve usar “pulso/pulsos” em rótulos visíveis.
- 21/11/2026: o Claude não precisa nem deve criar clones Git desta tarefa. O trabalho deve começar no checkout já disponibilizado pela sessão, preservando o repositório existente e usando uma branch de trabalho apropriada, sem inicializar ou duplicar o projeto em diretórios paralelos.
- 21/11/2026: preparar no handoff cinco fluxogramas do Material e Métodos em formato Mermaid: arquitetura geral, ciclo mensal, construção dos cenários, calibração/evidências e escada de interpretação. A tabela de referências limita cada uso à evidência disponível e mantém pendentes inventários, metadados TECHS e confirmação empírica independente.
- 21/11/2026: manter em `handoff_claude/diagramas/` as fontes Mermaid auditáveis e exportações PNG/SVG dos cinco fluxogramas. As imagens acompanham a distinção científica entre verificação, calibração, comparação bibliográfica e confirmação empírica pendente.
- 21/11/2026: fechar a regeneração local do DOCX/PDF completo nesta branch sem publicar ou mascarar divergências. Preservar o crosscheck direto de r3PG e declarar explicitamente que o validador oficial DOCX continua indisponível.
- 21/11/2026: corrigir o auditor para ler `experimentos/r_check/resultado_crosscheck.csv`, com 23.873 pares por variável e limite de diferença relativa de 2e-13. Não usar o merge mensal como RQEM sem saída disponível.
- 21/11/2026: incorporar ao corpo do TCC os cinco fluxogramas reais do Material e Métodos, posicionados nas seções pertinentes. Os nomes visíveis seguem “ataque isolado”, “dois ataques” e “ataques anuais”; a cadeia mantém distinção entre verificação, calibração, comparação bibliográfica e confirmação empírica pendente.
- 21/11/2026: apresentar o Fluxograma 2 como leitura horizontal em três módulos (“Entradas do mês”, “Processo mensal” e “Atualização e saída”), preservando o ciclo visual de retorno ao próximo mês. Não considerar a reorganização do Google Drive concluída sem confirmação direta da pasta 10 e da pasta de referências.
- 22/11/2026: usar o `.venv` local do worktree para auditoria e geração do DOCX, mantendo `.venv` fora do Git e sem alterar o motor científico ou publicar em `main`.
- 22/11/2026: não atribuir nem excluir causalidade de VPD para os ganhos simulados. Preservar `vpd_day` e todas as equações do motor; comparar entradas padrão e alternativa baseada em RH2M nos mesmos cenários e controles, com ASWmax local. A alternativa adapta a forma de RH média da FAO-56 e é menos recomendada que RH máxima/mínima; tratá-la como sensibilidade, não validação. IMP fica como diagnóstico (fT=0); o Random Forest continua sem VPD entre os preditores. Declarar a falta de acesso aos dados brutos TECHS como limitação, sem solicitar esses dados.
- 24/11/2026: integrar o curso/laboratório ao aplicativo estático existente, preservando o motor científico `Modelo3PG.run` e mantendo D6 como estágio final para saídas, testes e auditoria. No último estágio, o controle de avanço deve anunciar a conclusão da trilha e ficar desativado, evitando sugerir uma etapa inexistente.
- 24/11/2026: a pedido do usuário, manter as abas de navegação mas quebrá-las em linhas responsivas, eliminando a barra horizontal; usar para o curso a paleta off-white da Akademia e preservar contraste suficiente nos estados desativados.
- 24/11/2026: tornar o tutorial do simulador mais guiado com máscara em toda a tela e abertura visual no componente explicado a cada passo. Manter a navegação interativa, mover a caixa de texto para evitar o alvo e respeitar a preferência de movimento reduzido; não alterar conteúdo nem cálculos do modelo.
- 26/11/2026: a academia deve acolher desde graduandos sem experiência com modelagem até usuários avançados, com interface amigável. A entrada permanece simples; o mapa do fluxo matemático é um guia opcional, não a primeira tela. A trilha do 3-PG e a extensão de desfolha são módulos distintos, identificando desfolha explicitamente como extensão, fora do núcleo original.
- 26/11/2026: formalizar a entrada da plataforma como escolha entre Aprender (exemplo de base e explicações progressivas) e Científico (parâmetros completos do material). Ambos preservam a simulação corrente ao alternar; o 3-PG sem extensões é a base inicial, o fluxograma A–D6 fica disponível nos dois modos e desfolha/outros danos só aparecem na aba de extensão.
- 30/11/2026: manter o Notion como caderno pessoal do autor, sem incorporá-lo nem sincronizá-lo com a Akademia. A página inicial mostra a marca e “Iniciar simulador”, abrindo então a escolha de modo; configurações personalizáveis e referências/créditos ficam disponíveis antes e depois do início. Entradas científicas seguem no Modo Científico; nenhuma preferência visual altera o motor.
- 30/11/2026: publicar a Akademia no GitHub Pages público a partir de `main`/`docs`, com HTTPS obrigatório, para que atualizações integradas a `main` sejam servidas pelo mesmo endereço. A entrada redesenhada foi publicada após sua integração à `main` pelo PR #15.
- 30/11/2026: ao abrir o compêndio de Conceitos por um termo do tutorial, pausar visualmente o tutorial para que a explicação tenha foco; ao fechar, retomar no mesmo passo. Transições do cartão duram 190 ms e respeitam `prefers-reduced-motion`.
- 30/11/2026: aceitar o crosscheck integral r3PG C1–C5 somente quando a saída registrar hash MD5 idêntico ao da tabela de parâmetros vigente; não usar resumos R históricos sem essa proveniência.
```

## memoria/tecnico.md

```markdown
# Contexto técnico
- Python 3.11+ (numpy, pandas, scikit-learn, SALib opcional); Node 18+ com `docx` para gerar o TCC; LibreOffice para PDF.
- Modelo: `modelo/threepg_pjs.py`, `run_3pg_pjs(site, species, climate, params, defoliation_events=, efficiency_events=, mortality_events=, compensation=)`.
  - v1/v2: desfolha W_F·(1−d) no início do mês; perda de eficiência α·(1−r); mortalidade N·(1−m).
  - v3 (compensação, opcional): enquanto W_F < W_F,ref: U_ef = 1+(U−1)·f_SW sobre α; condutância ×(gC_ref/gC)^γ (teto 1/(1−0,45)); partição η_F' = η_F + a·déficit·(η_S+η_R).
- Convenção temporal: plantio 2015-01; A1 começa aos 12 meses (2016-01), materiais de Borges aos 3 (2015-04); fim 2023-01; "k" = mês da simulação de referência; rotação = k72 (84 meses de idade).
- Materiais: A1 (Caldeira et al., 2020); C5, C2, C4 (Borges, 2009). A1 em Imperatriz, Almeirim e Araripina = diagnóstico (f_T = 0 em vários meses).
- Locais: IND, TB, IMP (originais); ALM (Amazônia), ARA (Caatinga), ELD (Pampa). Bioma: IBGE 2024 (`biomas/bioma2024.csv`).
```

## calibracao/saida/calibracao_d0999.json

```json
{
 "d_evento": 0.999,
 "gam": 1.0,
 "u_meses": 1,
 "dossel_borges": "techs",
 "observado_C5": {
  "CAP": 24.194,
  "altura": 19.078,
  "volume": 52.866
 },
 "original_C5": {
  "volume": 66.5799482410816,
  "CAP": 29.70124617462966,
  "altura": 36.08195464771329
 },
 "U": {
  "media": 1.1759669864514157,
  "q05": 1.01,
  "q50": 1.18,
  "q95": 1.34
 },
 "a": {
  "media": 0.6123917401127346,
  "q05": 0.225,
  "q50": 0.625,
  "q95": 0.975
 },
 "corr_post": -0.014687414245374673,
 "melhor_ajuste": {
  "U": 1.03,
  "a": 0.65,
  "volume": 50.96194824035663,
  "CAP": 20.476956529977976,
  "altura": 25.24743472348574
 },
 "preditiva_media_C5": {
  "volume": 50.880729782850864,
  "CAP": 20.454425584021216,
  "altura": 25.217394556332565
 },
 "validacao_A1_urocam": {
  "observado": {
   "volume": 58.991,
   "CAP": 22.939
  },
  "original": {
   "volume": 79.34091434001425,
   "CAP": 40.66777101660624
  },
  "calibrado_media": {
   "volume": 66.4573367094224,
   "CAP": 30.634108219520613
  },
  "calibrado_q05": {
   "volume": 59.60754206440188,
   "CAP": 25.923746812105776
  },
  "calibrado_q95": {
   "volume": 76.87871631715122,
   "CAP": 38.41461843730944
  }
 }
}
```

## calibracao/saida/calibracao_d099.json

```json
{
 "d_evento": 0.99,
 "gam": 1.0,
 "u_meses": 1,
 "dossel_borges": "techs",
 "observado_C5": {
  "CAP": 24.194,
  "altura": 19.078,
  "volume": 52.866
 },
 "original_C5": {
  "volume": 56.18822499858012,
  "CAP": 23.306969363127784,
  "altura": 28.609570815040474
 },
 "U": {
  "media": 1.1692527587799855,
  "q05": 1.01,
  "q50": 1.17,
  "q95": 1.34
 },
 "a": {
  "media": 0.3803313329212073,
  "q05": 0.025,
  "q50": 0.35,
  "q95": 0.875
 },
 "corr_post": -0.044727832999155996,
 "melhor_ajuste": {
  "U": 1.32,
  "a": 0.05,
  "volume": 50.95518860578194,
  "CAP": 20.473431991080528,
  "altura": 25.243227052867145
 },
 "preditiva_media_C5": {
  "volume": 46.90199528255253,
  "CAP": 18.443250801198186,
  "altura": 22.8071234486654
 },
 "validacao_A1_urocam": {
  "observado": {
   "volume": 58.991,
   "CAP": 22.939
  },
  "original": {
   "volume": 75.45035813846103,
   "CAP": 37.18041617470538
  },
  "calibrado_media": {
   "volume": 62.23964912142403,
   "CAP": 27.86163023892449
  },
  "calibrado_q05": {
   "volume": 54.45644365139538,
   "CAP": 22.921407394792393
  },
  "calibrado_q95": {
   "volume": 74.22730966056018,
   "CAP": 36.16125781202758
  }
 }
}
```

## calibracao/calibrar.py

```python
"""Calibração bayesiana da compensação (U, a) contra Bertulio et al. (2008), clone urograndis (simulado com C5).
Verossimilhança gaussiana nas perdas ajustadas pela linha de base (volume, CAP, altura; pontos percentuais),
com desvio σ desconhecido marginalizado numericamente (prior meia-normal, escala 10 p.p.). Priores uniformes:
U ~ U(1; 1,35) (aumento de até 35% da fotossíntese: Pinkard et al., 1998, citado por Quentin et al., 2011);
a ~ U(0; 1). γ (condutância) foi calibrado antes, com Quentin et al. (2011) (calibrar_gamma.py), e fica fixo aqui.
Correção de 02/11/2026: a versão anterior ajustava com γ = 0 e simulava com γ = 0,5, embora γ altere as perdas do C5.
Validação independente: urocam (Bertulio) simulado com A1, que não entra no ajuste."""
import json, sys, numpy as np, pandas as pd
import protocolo as p
GAMMA = json.load(open("saida/gamma_quentin2011.json"))["gamma_calibrado"]  # γ calibrado com Quentin et al. (2011), fixo na calibração de U e a
U_MESES = json.load(open("saida/regra_compensacao.json"))["u_meses"]  # U só no mês do ataque (Turnbull et al., 2007; Quentin et al., 2012)
d_ev = float(sys.argv[1]) if len(sys.argv) > 1 else 0.999
U = np.round(np.arange(1.0, 1.3501, 0.01), 3); A = np.round(np.arange(0.0, 1.0001, 0.025), 3)
obs = p.observado("C5"); vs = ["volume", "CAP", "altura"]; y = np.array([obs[v] for v in vs])
SIG = np.linspace(0.5, 40, 160); prior_sig = np.exp(-0.5 * (SIG / 10) ** 2)
linhas = []
for u in U:
    for a in A:
        L = p.perdas("C5", {"U": u, "a": a, "gam": GAMMA, "u_meses": U_MESES}, d=d_ev); m = np.array([L[v] for v in vs])
        sse = float(((m - y) ** 2).sum())
        lik = (prior_sig * SIG ** -3 * np.exp(-sse / (2 * SIG ** 2))).sum()
        linhas.append(dict(U=u, a=a, sse=sse, lik=lik, **{f"L_{v}": L[v] for v in vs}))
G = pd.DataFrame(linhas); G["post"] = G.lik / G.lik.sum()
def resumo(col):
    s = G.groupby(col).post.sum(); c = s.cumsum()
    return dict(media=float((s.index * s).sum()), q05=float(s.index[(c >= 0.05).argmax()]), q50=float(s.index[(c >= 0.5).argmax()]),
                q95=float(s.index[(c >= 0.95).argmax()]))
best = G.loc[G.sse.idxmin()]
post_pred = {v: float((G[f"L_{v}"] * G.post).sum()) for v in vs}
# amostras do posterior para validação e propagação
rng = np.random.default_rng(2026); idx = rng.choice(len(G), size=200, p=G.post.values)
amostras = G.iloc[idx][["U", "a"]].reset_index(drop=True); amostras["gam"] = GAMMA; amostras["u_meses"] = U_MESES
val = []
obsA = p.observado("A1")
for r in amostras.itertuples():
    L = p.perdas("A1", {"U": r.U, "a": r.a, "gam": r.gam, "u_meses": U_MESES}, d=d_ev); val.append(dict(volume=L["volume"], CAP=L["CAP"]))  # γ = GAMMA nas amostras
V = pd.DataFrame(val); L0 = p.perdas("A1", None, d=d_ev); L0c = p.perdas("C5", None, d=d_ev)
import clones as _cl
out = dict(d_evento=d_ev, gam=GAMMA, u_meses=U_MESES, dossel_borges=_cl.DOSSEL, observado_C5=obs, original_C5={v: L0c[v] for v in vs},
           U=resumo("U"), a=resumo("a"), corr_post=float(np.cov(np.vstack([G.U, G.a]), aweights=G.post)[0, 1] / np.sqrt(np.cov(G.U, aweights=G.post) * np.cov(G.a, aweights=G.post))),
           melhor_ajuste=dict(U=float(best.U), a=float(best.a), **{v: float(best[f"L_{v}"]) for v in vs}),
           preditiva_media_C5=post_pred,
           validacao_A1_urocam=dict(observado={k: obsA[k] for k in ["volume", "CAP"]}, original={k: L0[k] for k in ["volume", "CAP"]},
                                    calibrado_media={k: float(V[k].mean()) for k in V}, calibrado_q05={k: float(V[k].quantile(.05)) for k in V},
                                    calibrado_q95={k: float(V[k].quantile(.95)) for k in V}))
tag = str(d_ev).replace(".", "")
G.to_csv(f"saida/grade_posterior_d{tag}.csv", index=False); amostras.to_csv(f"saida/amostras_posterior_d{tag}.csv", index=False)
json.dump(out, open(f"saida/calibracao_d{tag}.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
```

## calibracao/protocolo.py

```python
"""Protocolo de Bertulio et al. (2008) no 3-PG: plantio 2006-02, desfolhas 2007-04 e 2008-01, avaliação 2008-04-30
(26 meses). Mesmo código do confronto do TCC (experimentos/adversarial_e_literatura.py), agora com compensação v3."""
import sys
from pathlib import Path
import numpy as np, pandas as pd
R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / "experimentos")); sys.path.insert(0, str(R / "modelo"))
import clima
from clones import params, MATERIAIS
from threepg_pjs import run_3pg_pjs
clima.SITIOS["CV"] = dict(nome="Campo Verde-MT", arquivo="POWER_daily_campo_verde_20060101_20081231.csv",
                          lat=-15.5456, lon=-55.1664, papel="literatura")
CV = clima.clima_mensal("CV")
OBS = pd.read_csv(R / "revisao" / "dados_tratamentos_observados_verificado.csv")
OBS = OBS[(OBS.study_id == "Bertulio_2008") & (OBS.idade_meses == 26)]
ALVO = {"C5": "E. urophylla × E. grandis (urograndis)", "A1": "E. urophylla × E. camaldulensis (urocam)"}
VAR = [("volume", "volume"), ("dbh", "CAP"), ("height", "altura")]
def sim(mat, ev=None, comp=None):
    M = MATERIAIS[mat]; frm = "2007-02" if mat == "A1" else "2006-05"
    site = dict(latitude=-15.5456, altitude=0, soil_class=-1, asw_i=190.6, asw_min=0, asw_max=190.6, **{"from": frm, "to": "2008-06"})
    sp = dict(planted="2006-02", fertility=M["FR_ref"], stems_n=10000 / 9, biom_stem=M["WS0"], biom_root=M["WR0"], biom_foliage=M["WF0"])
    return run_3pg_pjs(site, sp, CV, params(mat), defoliation_events=ev, compensation=comp)
_CTRL = {}
def perdas(mat, comp=None, d=0.999, data="2008-04-30"):
    if mat not in _CTRL: _CTRL[mat] = sim(mat)
    c = _CTRL[mat]; t = sim(mat, {"2007-04": d, "2008-01": d}, comp)
    cc = c.set_index(c.date.astype(str)); tt = t.set_index(t.date.astype(str))
    return {vo: 100 * (1 - tt[vs][data] / cc[vs][data]) for vs, vo in VAR}
def observado(mat):
    o = OBS[OBS.especie_ou_clone == ALVO[mat]]
    return {r.variavel: r.L_obs_pct_ajustado_linha_base for r in o.itertuples()}
if __name__ == "__main__":
    for mat in ["C5", "A1"]:
        print(mat, "obs", {k: round(v, 1) for k, v in observado(mat).items()})
        for comp in [None, {"U": 1.35}, {"gam": 1}, {"a": 1}, {"U": 1.35, "gam": 1, "a": 1}]:
            print("  ", comp, {k: round(v, 1) for k, v in perdas(mat, comp).items()})
```

## experimentos/clima.py

```python
"""Clima mensal para o r3PG a partir dos CSV diários NASA POWER (API, comunidade AG, 2015–2024).
Agregação: tmp_min/tmp_max = média mensal; prcp = soma; srad = média (MJ m-2 d-1);
frost_days = nº de dias com T2M_MIN <= 0 °C; tmp_ave e vpd_day = fórmulas internas do r3PG
(prepare_climate: (Tmin+Tmax)/2 e ½[es(Tmax)−es(Tmin)], VPD diurno do 3-PG, em mbar)."""
from pathlib import Path
import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1] / "clima" / "power_api"
SITIOS = {
    "IND": dict(nome="Indianópolis-MG", arquivo="POWER_daily_indianopolis_20150101_20241231.csv",
                lat=-19.0389, lon=-47.9169, papel="estudo de caso principal"),
    "TB": dict(nome="Telêmaco Borba-PR", arquivo="POWER_daily_telemaco_borba_20150101_20241231.csv",
               lat=-24.3239, lon=-50.6158, papel="extrapolação (clima subtropical; 8 dias com Tmin<=0)"),
    "IMP": dict(nome="Imperatriz-MA", arquivo="POWER_daily_imperatriz_20150101_20241231.csv",
                lat=-5.52583, lon=-47.4758, papel="extrapolação (clima quente)"),
    # Locais por bioma (bioma predominante do município: IBGE, 2024). Coordenadas: OpenStreetMap (Nominatim).
    "ALM": dict(nome="Almeirim-PA (Monte Dourado)", arquivo="POWER_daily_almeirim_monte_dourado_20150101_20241231.csv",
                lat=-0.8654, lon=-52.5396, papel="Amazônia; plantios da Jari (McNabb e Wadouski, 1999)"),
    "ARA": dict(nome="Araripina-PE", arquivo="POWER_daily_araripina_20150101_20241231.csv",
                lat=-7.5769, lon=-40.5039, papel="Caatinga; clones do Polo Gesseiro do Araripe (IPA)"),
    "ELD": dict(nome="Eldorado do Sul-RS", arquivo="POWER_daily_eldorado_do_sul_20150101_20241231.csv",
                lat=-30.0232, lon=-51.3830, papel="Pampa; sítio TECHS 6 (Binkley et al., 2017)"),
}
BIOMA = {"IND": "Cerrado", "IMP": "Cerrado", "TB": "Mata Atlântica", "ALM": "Amazônia", "ARA": "Caatinga", "ELD": "Pampa"}


def ler_diario(caminho):
    linhas = open(caminho, encoding="utf-8").read().splitlines()
    ini = next(i for i, l in enumerate(linhas) if l.startswith("YEAR,"))
    d = pd.read_csv(caminho, skiprows=ini)
    if (d <= -990).any().any():
        raise ValueError(f"{caminho}: códigos -999 presentes")
    d["date"] = pd.to_datetime(d.YEAR.astype(str), format="%Y") + pd.to_timedelta(d.DOY - 1, unit="D")
    full = pd.date_range(d.date.min(), d.date.max())
    if len(full.difference(d.date)):
        raise ValueError(f"{caminho}: dias faltantes")
    return d


def clima_mensal(sitio):
    d = ler_diario(RAIZ / SITIOS[sitio]["arquivo"])
    g = d.groupby([d.date.dt.year.rename("year"), d.date.dt.month.rename("month")])
    m = pd.DataFrame(dict(tmp_min=g.T2M_MIN.mean(), tmp_max=g.T2M_MAX.mean(), prcp=g.PRECTOTCORR.sum(),
                          srad=g.ALLSKY_SFC_SW_DWN.mean(),
                          frost_days=g.T2M_MIN.apply(lambda x: int((x <= 0).sum())),
                          n=g.size())).reset_index()
    dim = pd.to_datetime(dict(year=m.year, month=m.month, day=1)).dt.days_in_month
    if (m.n != dim).any():
        raise ValueError("mês incompleto")
    es = lambda t: 6.10780 * np.exp(17.2690 * t / (237.30 + t))
    m["tmp_ave"] = (m.tmp_min + m.tmp_max) / 2
    m["vpd_day"] = (es(m.tmp_max) - es(m.tmp_min)) / 2
    return m.drop(columns="n")


def vpd_rh2m_mensal(sitio):
    """VPD diário com RH2M média e Tmax/Tmin, agregado pela média mensal (mbar)."""
    d = ler_diario(RAIZ / SITIOS[sitio]["arquivo"])
    obrigatorias = {"T2M_MAX", "T2M_MIN", "RH2M", "date"}
    faltantes = obrigatorias.difference(d.columns)
    if faltantes:
        raise ValueError(f"{sitio}: dados NASA POWER sem colunas {sorted(faltantes)}")
    if d[["T2M_MAX", "T2M_MIN", "RH2M"]].isna().any().any():
        raise ValueError(f"{sitio}: Tmax/Tmin/RH2M contém valores ausentes")
    if ((d.RH2M < 0) | (d.RH2M > 100)).any():
        raise ValueError(f"{sitio}: RH2M fora do intervalo de 0 a 100%")
    es = lambda t: 6.10780 * np.exp(17.2690 * t / (237.30 + t))
    es_dia = (es(d.T2M_MAX) + es(d.T2M_MIN)) / 2.0
    vpd_dia = es_dia * (1.0 - d.RH2M / 100.0)
    agrupado = d.groupby([d.date.dt.year.rename("year"), d.date.dt.month.rename("month")])
    saida = vpd_dia.groupby([d.date.dt.year.rename("year"), d.date.dt.month.rename("month")]).mean()
    dias = agrupado.size()
    esperado = pd.to_datetime(
        dict(year=dias.index.get_level_values(0),
             month=dias.index.get_level_values(1), day=1)
    ).dt.days_in_month
    if not (dias.to_numpy() == esperado.to_numpy()).all():
        raise ValueError(f"{sitio}: há mês incompleto na série de VPD baseada em RH2M")
    return saida.rename("vpd_rh2m").reset_index()
```

## experimentos/clones.py

```python
"""
Conjuntos de parâmetros r3PG (82) por material genético, com origem de cada valor.

A1  = Eucalyptus urophylla, clone A1 — Caldeira et al. (2020), Tabela 1 e §2.7 (conferido no PDF).
C1..C5 = híbridos E. grandis × E. urophylla — Borges (2009, dissertação UFV), Tabela 9, pp. 43–44
         (conferida no PDF; idêntica às colunas 'Eucalyptus grandis x urophylla2..6' do 3PGmix.Data.xls).
         C1 = clone 3334 Curvelo; C2 = 3336 Curvelo; C3 = 3334 Itacambira; C4 = 3336 Itacambira;
         C5 = modelo geral para o Cerrado (dados de 3334/3336 Itacambira + 3336 Curvelo).

Lacunas (parâmetros ausentes nas duas fontes) são preenchidas com o MESMO critério para todos os
materiais: coluna E. globulus do 3PGmix.Data.xls (= padrão Sands & Landsberg 2002), ou valor neutro.
Nenhum valor de um clone foi usado em outro.

Exceções documentadas:
 * Volume: Borges (Tab. 4) ajusta V em m3/ha diretamente de dap; a fórmula do r3PG (aV·dap^nVB·N) é
   por árvore -> incompatível. Para todos os materiais o volume usa o caminho de biomassa (aV = 0):
   V = Ws·(1 − fracBB)/ρ.
 * Altura: Caldeira não publica alometria de altura (aH = 0 -> altura indisponível); Borges publica
   H = aH·dap^nHB (Tab. 4/9), usada com nHC = 0.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cenarios"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "modelo"))
from parametros_caldeira_r3pg import P as P_CALDEIRA  # noqa: E402
from threepg_pjs import PAR_FORTRAN  # noqa: E402

# ---------- Borges (2009), Tabela 9 — transcrição conferida na imagem das páginas 43–44 ----------
B9 = {  #            C1      C2      C3      C4      C5
    "WF0":       (0.110, 0.170, 0.162, 0.170, 0.168),
    "WS0":       (0.064, 0.116, 0.075, 0.116, 0.106),
    "WR0":       (0.080, 0.100, 0.093, 0.100, 0.099),
    "pFS2":      (0.95, 1.72, 1.00, 1.00, 1.64),
    "pFS20":     (0.10, 0.11, 0.17, 0.17, 0.15),
    "aWs":       (0.007, 0.011, 0.013, 0.043, 0.020),
    "nWs":       (3.60, 3.35, 3.27, 2.82, 3.11),
    "pRx":       (0.5,) * 5, "pRn": (0.1,) * 5,
    "gammaF1":   (0.07,) * 5, "gammaF0": (0.001,) * 5, "tgammaF": (4.0,) * 5,
    "gammaR":    (0.025,) * 5,
    "Tmin":      (8.0,) * 5, "Topt": (25.0,) * 5, "Tmax": (40.0,) * 5,
    "m0":        (0.0,) * 5, "fN0": (0.5,) * 5, "fNn": (1.0,) * 5,
    "FR":        (0.9,) * 5,
    "MaxAge":    (9.0,) * 5, "nAge": (4.0,) * 5, "rAge": (0.95,) * 5,
    "SLA0":      (15.17, 12.69, 14.09, 14.43, 13.74),
    "SLA1":      (6.11, 8.60, 6.60, 7.48, 7.56),
    "tSLA":      (1.13, 0.73, 1.49, 1.42, 1.23),
    "k":         (0.5,) * 5, "fullCanAge": (2.0,) * 5,
    "MaxIntcptn": (0.15,) * 5, "LAImaxIntcptn": (3.33,) * 5,
    "alphaCx":   (0.09, 0.08, 0.08, 0.08, 0.08),
    "y":         (0.5,) * 5,
    "MaxCond":   (0.01, 0.02, 0.02, 0.02, 0.02),
    "LAIgcx":    (3.33,) * 5, "CoeffCond": (0.0324,) * 5, "BLcond": (0.2,) * 5,
    "wSx1000":   (300.0,) * 5,
    "fracBB0":   (0.54, 0.60, 0.53, 0.62, 0.59),
    "fracBB1":   (0.14, 0.14, 0.23, 0.15, 0.19),
    "tBB":       (2.19, 1.68, 2.85, 2.47, 2.17),
    "rho0":      (0.430, 0.409, 0.391, 0.345, 0.382),
    "rho1":      (0.580, 0.473, 0.539, 0.502, 0.505),
    "tRho":      (3.892, 2.917, 2.202, 2.175, 2.264),
    "aH":        (0.62, 0.50, 0.56, 0.57, 0.67),
    "nHB":       (1.36, 1.42, 1.34, 1.31, 1.27),
}

# lacunas: mesmo critério aplicado a Caldeira (coluna E. globulus / neutro / processo desligado)
LACUNAS = {
    "leafgrow": (0, "ESTRUTURAL: perenifólia"), "leaffall": (0, "ESTRUTURAL: perenifólia"),
    "kF": (0.0, "ADAPTADO E. globulus (ausente na fonte)"),
    "SWconst0": (0.4, "soil_class=4 (classe C, muito argiloso, Borges Tab.9) -> 0,4"),
    "SWpower0": (3.0, "soil_class=4 -> 3"),
    "fCalpha700": (1.4, "NEUTRO com CO2=350"), "fCg700": (0.7, "NEUTRO com CO2=350"),
    "gammaN1": (0.0, "AUSENTE_ZERO"), "gammaN0": (0.0, "AUSENTE_ZERO"), "tgammaN": (0.0, "AUSENTE_ZERO"),
    "ngammaN": (1.0, "AUSENTE_ZERO"),
    "thinPower": (1.5, "ADAPTADO E. globulus"), "mF": (0.0, "ADAPTADO E. globulus"),
    "mR": (0.2, "ADAPTADO E. globulus"), "mS": (0.2, "ADAPTADO E. globulus"),
    "cVPD": (5.0, "NEUTRO: só 3-PGmix"), "MinCond": (0.0, "ADAPTADO E. globulus"),
    "RGcGW": (0.66, "NEUTRO d13C"), "D13CTissueDif": (2.0, "NEUTRO d13C"), "aFracDiffu": (4.4, "NEUTRO d13C"),
    "bFracRubi": (27.0, "NEUTRO d13C"), "CrownShape": (3, "NEUTRO 3-PGmix"),
    "nHC": (0.0, "Borges Tab.4: H = aH·dap^nHB (sem termo de competição)"),
    "aV": (0.0, "ESTRUTURAL: volume por biomassa (ver docstring)"), "nVB": (0.0, "idem"), "nVH": (0.0, "idem"),
    "nVBH": (0.0, "idem"),
    "aK": (0.0, "NEUTRO"), "nKB": (0.0, "NEUTRO"), "nKH": (0.0, "NEUTRO"), "nKC": (0.0, "NEUTRO"),
    "nKrh": (0.0, "NEUTRO"), "aHL": (0.0, "NEUTRO"), "nHLB": (0.0, "NEUTRO"), "nHLL": (0.0, "NEUTRO"),
    "nHLC": (0.0, "NEUTRO"), "nHLrh": (0.0, "NEUTRO"),
    "Qa": (-90.0, "ADAPTADO E. globulus"), "Qb": (0.8, "ADAPTADO E. globulus"),
    "gDM_mol": (24.0, "ADAPTADO"), "molPAR_MJ": (2.3, "ADAPTADO"),
}


# Correção do dossel (02/11/2026): com a queda de folhas e a partição para folhas de Borges (2009), os clones formam
# IAF de 8 a 11 entre 2 e 3 anos, contra 3,0 a 3,8 medidos na rede TECHS. Esses três parâmetros passam a ser os da
# parametrização TECHS (Caldeira et al., 2020, clone A1); o resto continua de Borges. Para reproduzir a versão
# anterior: variável de ambiente TCC_DOSSEL=borges.
import os as _os
DOSSEL = _os.environ.get("TCC_DOSSEL", "techs")
DOSSEL_TECHS = ("gammaF1", "gammaF0", "pFS2")


def _borges(i):
    P = {}
    for k_, v in B9.items():
        if k_ in ("WF0", "WS0", "WR0", "FR"):
            continue
        P[k_] = (float(v[i]), f"FONTE Borges 2009 Tab.9 (C{i+1})")
    if DOSSEL == "techs":
        for k_ in DOSSEL_TECHS:
            P[k_] = (float(P_CALDEIRA[k_][0]), "FONTE Caldeira et al. 2020 (TECHS): dossel corrigido, IAF de Borges irreal")
    for k_, v in LACUNAS.items():
        P.setdefault(k_, v)
    assert set(P) == set(PAR_FORTRAN), set(PAR_FORTRAN) ^ set(P)
    return P


MATERIAIS = {
    "A1": dict(nome="E. urophylla clone A1 (Caldeira et al. 2020)", P=P_CALDEIRA,
               idade_inicial_meses=12, WF0=2.07, WS0=5.47, WR0=1.09, FR_ref=0.8,
               regiao="multissítio Brasil (TECHS); calibrado/validado até 80 meses"),
}
for i, rot in enumerate(["C1", "C2", "C3", "C4", "C5"]):
    desc = ["clone 3334, Curvelo-MG", "clone 3336, Curvelo-MG", "clone 3334, Itacambira-MG",
            "clone 3336, Itacambira-MG", "modelo geral Cerrado-MG"][i]
    MATERIAIS[rot] = dict(nome=f"E. grandis × E. urophylla {desc} (Borges 2009)", P=_borges(i),
                          idade_inicial_meses=3, WF0=B9["WF0"][i], WS0=B9["WS0"][i], WR0=B9["WR0"][i],
                          FR_ref=B9["FR"][i], regiao=desc)


def params(material):
    return {k_: float(v[0]) for k_, v in MATERIAIS[material]["P"].items()}


def origem(material):
    return {k_: v[1] for k_, v in MATERIAIS[material]["P"].items()}
```

## biomas/ptf_zarc.py

```python
"""PTF-ZARC (Teixeira et al., 2021, Equação 9): água disponível AD (mm cm-1) a partir de areia total (AT),
silte (SIL) e argila (ARG), em %. CAD 0–2 m = AD × 200 cm."""
def ad_mm_cm(at, sil, arg):
    x = (-0.02128887 * at - 0.01005814 * sil - 0.01901894 * arg + 0.0001171219 * at * sil
         + 0.0002073924 * at * arg + 0.00006118707 * sil * arg - 0.000006373789 * at * sil * arg)
    return (1 + 0.35941 * x) ** 2.78474 * 10
def cad_2m(at, sil, arg):
    return ad_mm_cm(at, sil, arg) * 200
if __name__ == "__main__":
    # conferência com SOLOS_LOCAIS.md: TECHS 22 (21/23/56) -> 213 mm; TECHS 9 (11/9/80) -> 160 mm
    print(round(cad_2m(21, 23, 56)), round(cad_2m(11, 9, 80)))
```

## biomas/soilgrids_wcs.py

```python
"""Textura SoilGrids 2.0 (Poggio et al., 2021) por WCS (maps.isric.org), 6 camadas 0–200 cm, em 8 pontos a
±0,08° (~9 km) da sede (grade 3×3 sem o centro), mesmo desenho usado para Imperatriz. Unidade WCS: g/kg -> %.
CAD 0–2 m = Σ AD_PTF-ZARC(camada) × espessura."""
import sys, io, json, time, urllib.request
import numpy as np, tifffile
sys.path.insert(0, __file__.rsplit("/", 1)[0]); from ptf_zarc import ad_mm_cm
CAM = [("0-5cm", 0, 5), ("5-15cm", 5, 15), ("15-30cm", 15, 30), ("30-60cm", 30, 60), ("60-100cm", 60, 100), ("100-200cm", 100, 200)]
def valor(prop, prof, lon, lat, d=0.003):
    url = (f"https://maps.isric.org/mapserv?map=/map/{prop}.map&SERVICE=WCS&VERSION=2.0.1&REQUEST=GetCoverage"
           f"&COVERAGEID={prop}_{prof}_mean&FORMAT=image/tiff&SUBSET=long({lon-d},{lon+d})&SUBSET=lat({lat-d},{lat+d})"
           "&SUBSETTINGCRS=http://www.opengis.net/def/crs/EPSG/0/4326&OUTPUTCRS=http://www.opengis.net/def/crs/EPSG/0/4326")
    for t in range(4):
        try:
            a = tifffile.imread(io.BytesIO(urllib.request.urlopen(url, timeout=90).read())).astype(float)
            a = a[(a > 0) & (a < 1000)]
            return float(np.median(a)) / 10 if a.size else None
        except Exception as e:
            time.sleep(5)
    return None
def sitio(cod, lon0, lat0):
    out = []
    for i, dx in enumerate([-0.08, 0, 0.08]):
        for j, dy in enumerate([-0.08, 0, 0.08]):
            if dx == 0 and dy == 0: continue
            lon, lat = round(lon0 + dx, 4), round(lat0 + dy, 4); cam = []
            for prof, a, b in CAM:
                v = {p: valor(p, prof, lon, lat) for p in ("clay", "sand", "silt")}
                cam.append(dict(prof=prof, top=a, bot=b, **v))
            ok = all(None not in (c["clay"], c["sand"], c["silt"]) for c in cam)
            asw = sum(ad_mm_cm(c["sand"], c["silt"], c["clay"]) * (c["bot"] - c["top"]) for c in cam) if ok else None
            out.append(dict(sitio=cod, lon=lon, lat=lat, camadas=cam, asw=asw))
            print(cod, lon, lat, None if asw is None else round(asw, 1), [c["clay"] for c in cam], flush=True)
    return out
if __name__ == "__main__":
    res = sitio(sys.argv[1], float(sys.argv[2]), float(sys.argv[3]))
    json.dump(res, open(f"{__import__('os').path.join(__import__('os').path.dirname(__file__), '..', 'solos_fontes', 'soilgrids_wcs_' + sys.argv[1] + '.json')}", "w"), indent=1)
```

## modelo/threepg_pjs.py

```python
"""
threepg_pjs.py — Tradução linha a linha do núcleo 3-PGpjs do pacote r3PG v0.1.7
(Trotsiuk, Hartig & Forrester 2020, doi:10.1111/2041-210X.13474; código-fonte
github.com/trotsiuk/r3PG, commit e39bd8e9, arquivo src/md_3PG.f95), acrescida de
uma EXTENSÃO documentada: o módulo de desfolha (ver `defoliation_events`).

Escopo traduzido (o que o TCC usa):
  * 1 espécie/coorte; light_model = 1, transp_model = 1, phys_model = 1 (3-PGpjs)
  * height_model 1 ou 2; correct_bias = 0; calculate_d13c = 0; sem desbaste
  * espécies perenifólias e decíduas (a lógica de dormência foi mantida para
    permitir o teste de referência "Broadleaf 3-PGpjs" do r3PG)
Fora do escopo (gera erro explícito): 3-PGmix, correção de viés por Weibull,
desbastes, múltiplas espécies, d13C.

Convenção temporal herdada do r3PG: a linha 0 da saída é o ESTADO INICIAL no fim do
mês `from`; o crescimento começa no mês seguinte. A linha t corresponde ao fim do
mês (from + t meses) e usa o clima desse mês.

EXTENSÃO — desfolha (não existe no r3PG original):
  defoliation_events = {"AAAA-MM": d, ...}, 0 <= d < 1.
  No início do passo do mês indicado, ANTES da interceptação de luz:
      Wf_pos = Wf_pre * (1 - d) ; LAI = Wf_pos * SLA(t) * 0.1
  A biomassa removida (Wf_pre * d) é registrada no fluxo `biom_defol`, separado da
  serapilheira (`biom_loss_foliage`). Nenhum outro parâmetro é alterado (SLA, alphaCx,
  alocação e mortalidade seguem as equações originais). O crescimento posterior é
  calculado pelas equações do modelo, sem taxa de recuperação imposta.
"""
from __future__ import annotations
import numpy as np
import pandas as pd

# ---- constantes (src/md_decl_const.f95) ----
PI = 3.141592654
LN2 = 0.693147181
E20 = 2.2
MAX_SOIL_COND = 0.00250
LAMBDA = 2460000.0
RHO_AIR = 1.2
VPD_CONV = 0.000622
DAY_OF_YEAR = np.array([15, 46, 74, 105, 135, 166, 196, 227, 258, 288, 319, 349], float)
DAYS_IN_MONTH = np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], float)
B_N = 2  # iterações de correção (src/i_decl_var.h)

# ordem dos 82 parâmetros (src/i_read_param.h) — nomes internos do Fortran
PAR_FORTRAN = """pFS2 pFS20 aWs nWs pRx pRn gammaF1 gammaF0 tgammaF gammaR leafgrow leaffall
Tmin Topt Tmax kF SWconst0 SWpower0 fCalpha700 fCg700 m0 fN0 fNn MaxAge nAge rAge gammaN1
gammaN0 tgammaN ngammaN wSx1000 thinPower mF mR mS SLA0 SLA1 tSLA k fullCanAge MaxIntcptn
LAImaxIntcptn cVPD alphaCx y MinCond MaxCond LAIgcx CoeffCond BLcond RGcGW D13CTissueDif
aFracDiffu bFracRubi fracBB0 fracBB1 tBB rho0 rho1 tRho CrownShape aH nHB nHC aV nVB nVH
nVBH aK nKB nKH nKC nKrh aHL nHLB nHLL nHLC nHLrh Qa Qb gDM_mol molPAR_MJ""".split()
assert len(PAR_FORTRAN) == 82


def pulsos(from_ym: str, indices, d: float) -> dict:
    """Converte índices de mês da simulação em datas de evento.
    Convenção: índice k = linha k da saída = k-ésimo mês de crescimento após o estado
    inicial (`from`). Ex.: from='2014-12', k=12 -> '2015-12'; k=48 -> '2018-12'."""
    base = pd.Timestamp(from_ym + "-01")
    out = {}
    for k_ in indices:
        if int(k_) < 1:
            raise ValueError("O índice do pulso deve ser >= 1 (0 é o estado inicial).")
        out[(base + pd.DateOffset(months=int(k_))).strftime("%Y-%m")] = d
    if len(out) != len(list(indices)):
        raise ValueError("Índices de pulso repetidos.")
    return out


def params_from_table(table: pd.DataFrame, column: str) -> dict:
    """Converte a tabela de parâmetros do r3PG (82 linhas, na ordem oficial) num
    dicionário com os nomes internos do Fortran. `column` = coluna da espécie."""
    if len(table) != 82:
        raise ValueError("A tabela deve ter as 82 linhas de parâmetros do r3PG, na ordem oficial.")
    vals = table[column].astype(float).to_numpy()
    if np.isnan(vals).any():
        faltam = [table.iloc[i, 0] for i in np.where(np.isnan(vals))[0]]
        raise ValueError(f"Parâmetros sem valor (não serão inventados): {faltam}")
    return dict(zip(PAR_FORTRAN, vals))


def prepare_climate(climate: pd.DataFrame, start: str, end: str) -> pd.DataFrame:
    """Equivalente a r3PG::prepare_climate (caso com série completa, não 12 linhas)."""
    c = climate.copy()
    for col in ("tmp_min", "tmp_max", "prcp", "srad", "frost_days", "year", "month"):
        if col not in c:
            raise ValueError(f"Clima sem a coluna obrigatória '{col}'")
    if c[["tmp_min", "tmp_max", "prcp", "srad", "frost_days"]].isna().any().any():
        raise ValueError("Clima contém NA")
    c["date"] = pd.to_datetime(dict(year=c.year, month=c.month, day=1))
    d0, d1 = pd.Timestamp(start + "-01"), pd.Timestamp(end + "-01")
    if d0 < c.date.min() or d1 > c.date.max():
        raise ValueError("Período solicitado fora da cobertura do clima")
    c = c[(c.date >= d0) & (c.date <= d1)].copy()
    c["frost_days"] = np.minimum(c.frost_days, DAYS_IN_MONTH[c.month.to_numpy() - 1])
    if "tmp_ave" not in c:
        c["tmp_ave"] = (c.tmp_min + c.tmp_max) / 2
    if "vpd_day" not in c:
        es = lambda t: 6.10780 * np.exp(17.2690 * t / (237.30 + t))
        c["vpd_day"] = (es(c.tmp_max) - es(c.tmp_min)) / 2
    if "co2" not in c:
        c["co2"] = 350.0
    if "d13catm" not in c:
        c["d13catm"] = -7.1
    return c.reset_index(drop=True)


# ---------------- funções auxiliares (md_3PG.f95) ----------------
def f_dormant(month: int, leafgrow: int, leaffall: int) -> bool:
    if leafgrow > leaffall:
        return leaffall <= month <= leafgrow
    if leafgrow < leaffall:
        return month < leafgrow or month >= leaffall
    return False


def f_exp(x, g0, gx, tg, ng):
    if tg != 0:
        return gx + (g0 - gx) * np.exp(-LN2 * (x / tg) ** ng)
    return np.full_like(x, gx)


def f_exp_foliage(x, f1, f0, tg):
    if tg * f1 == 0:
        return np.full_like(x, f1)
    kg = 12.0 * np.log(1.0 + f1 / f0) / tg
    return f1 * f0 / (f0 + (f1 - f0) * np.exp(-kg * x))


def f_get_daylength(lat):
    slat, clat = np.sin(PI * lat / 180.0), np.cos(PI * lat / 180.0)
    sin_dec = 0.4 * np.sin(0.0172 * (DAY_OF_YEAR - 80.0))
    cos_h0 = -sin_dec * slat / (clat * np.sqrt(1.0 - sin_dec ** 2))
    dl = np.arccos(np.clip(cos_h0, -1, 1)) / PI
    dl = np.where(cos_h0 > 1, 0.0, dl)
    dl = np.where(cos_h0 < -1, 1.0, dl)
    return dl


def f_get_mortality(stems_n, ws, mS, wSx1000, thinPower):
    accuracy = 1.0 / 1000.0
    n = stems_n / 1000.0
    x1 = 1000.0 * mS * ws / stems_n
    i = 0
    while True:
        i += 1
        if n <= 0:
            break
        x2 = wSx1000 * n ** (1.0 - thinPower)
        fN = x2 - x1 * n - (1.0 - mS) * ws
        dfN = (1.0 - thinPower) * x2 / n - x1
        dN = -fN / dfN
        n = n + dN
        if abs(dN) <= accuracy or i >= 5:
            break
    return stems_n - 1000.0 * n


def run_3pg_pjs(site: dict, species: dict, climate: pd.DataFrame, params: dict,
                height_model: int = 1, defoliation_events: dict | None = None,
                settings: dict | None = None, efficiency_events: dict | None = None,
                mortality_events: dict | None = None, compensation: dict | None = None) -> pd.DataFrame:
    """Executa o 3-PGpjs. Retorna DataFrame mensal (linha 0 = estado inicial)."""
    if settings is not None:
        exig = dict(light_model=1, transp_model=1, phys_model=1, correct_bias=0, calculate_d13c=0)
        for k_, v_ in exig.items():
            if settings.get(k_, v_) != v_:
                raise NotImplementedError(f"Configuração não suportada nesta tradução: {k_}={settings[k_]}")
    np.seterr(all="ignore")
    P = {k_: np.float64(v_) for k_, v_ in params.items()}
    leafgrow, leaffall = int(P["leafgrow"]), int(P["leaffall"])

    clim = prepare_climate(climate, site["from"], site["to"])
    n_m = len(clim)
    tmin, tmax, tave = (clim[c].to_numpy(float) for c in ("tmp_min", "tmp_max", "tmp_ave"))
    prcp, srad, frost = (clim[c].to_numpy(float) for c in ("prcp", "srad", "frost_days"))
    vpd_day, co2 = clim.vpd_day.to_numpy(float), clim.co2.to_numpy(float)

    lat = float(site["latitude"])
    soil_class = int(site["soil_class"])
    ASW, asw_min, asw_max = float(site["asw_i"]), float(site["asw_min"]), float(site["asw_max"])
    year_i, month_i = map(int, site["from"].split("-"))
    year_p, month_p = map(int, species["planted"].split("-"))
    fertility = float(species["fertility"])

    # ---- eventos de desfolha (EXTENSÃO) ----
    dates = pd.date_range(pd.Timestamp(site["from"] + "-01"), periods=n_m, freq="MS")
    defol = np.zeros(n_m)
    for ym, frac in (defoliation_events or {}).items():
        frac = float(frac)
        if not (0.0 <= frac < 1.0):
            raise ValueError(f"Intensidade de desfolha deve estar em [0,1): {ym}={frac}")
        hit = np.where(dates == pd.Timestamp(ym + "-01"))[0]
        if len(hit) != 1:
            raise ValueError(f"Mês de desfolha fora da simulação: {ym}")
        if hit[0] == 0:
            raise ValueError("Desfolha no mês inicial não é permitida: a linha 0 é o estado inicial.")
        if defol[hit[0]] != 0.0:
            raise ValueError(f"Evento duplicado para {ym}")
        if f_dormant(int(dates[hit[0]].month), leafgrow, leaffall):
            raise ValueError("Desfolha em mês de dormência não é suportada.")
        defol[hit[0]] = frac

    # ---- EXTENSÃO v2: perda de eficiência fotossintética e mortalidade induzida ----
    def _serie(evts, nome):
        arr = np.zeros(n_m)
        for ym_, fr_ in (evts or {}).items():
            fr_ = float(fr_)
            if not (0.0 <= fr_ < 1.0):
                raise ValueError(f"{nome} deve estar em [0,1): {ym_}={fr_}")
            h_ = np.where(dates == pd.Timestamp(ym_ + "-01"))[0]
            if len(h_) != 1 or h_[0] == 0:
                raise ValueError(f"Mês de {nome} fora da simulação ou no mês inicial: {ym_}")
            arr[h_[0]] = fr_
        return arr
    effic = _serie(efficiency_events, "perda de eficiência")
    # ---- EXTENSÃO v3: compensação fisiológica após a desfolha (opcional; None = v2 idêntica) ----
    # Ativa enquanto a biomassa foliar estiver abaixo da biomassa anterior ao último evento (W_F < W_F,ref),
    # adaptação da regra do CABALA (Battaglia et al., 2011, em Pinkard et al., 2011: P = U·P enquanto B < B').
    #   U    : fator de aumento da eficiência quântica das folhas remanescentes (Pinkard et al., 2007; 1998);
    #          expresso só com água disponível: U_ef = 1 + (U − 1)·f_SW (Quentin et al., 2012).
    #   gam  : fração da condutância de dossel perdida que é restabelecida, (gC_ref/gC)^gam, limitada a
    #          1/(1 − 0,45) (homeostase observada com 45% de desfolha; Quentin et al., 2011).
    #   a    : desvio da partição para folhas, η_F' = η_F + a·def·(η_S + η_R), def = 1 − W_F/W_F,ref
    #          (aumento da razão folha:lenho e menor alocação a raízes; Eyles et al., 2009).
    #   u_meses (opcional, 02/11/2026): U só atua no mês do ataque e nos (u_meses − 1) seguintes; o aumento medido
    #          some em 3 a 5 semanas (Turnbull; Adams; Warren, 2007; Quentin et al., 2012). None = até a copa se refazer.
    comp = None
    if compensation:
        comp = dict(U=float(compensation.get("U", 1.0)), gam=float(compensation.get("gam", 0.0)),
                    a=float(compensation.get("a", 0.0)), u_meses=compensation.get("u_meses"))
        if comp["u_meses"] is not None:
            comp["u_meses"] = int(comp["u_meses"])
            if comp["u_meses"] < 1:
                raise ValueError("u_meses deve ser >= 1")
        if not (1.0 <= comp["U"] <= 2.0 and 0.0 <= comp["gam"] <= 1.0 and 0.0 <= comp["a"] <= 1.0):
            raise ValueError(f"Parâmetros de compensação fora do domínio: {comp}")
    GC_CAP = 1.0 / (1.0 - 0.45)
    wf_ref = 0.0
    t_ev = -10 ** 6
    mortind = _serie(mortality_events, "mortalidade induzida")

    # ---- INITIALISATION (age independent) ----
    day_length = 86400.0 * f_get_daylength(lat)
    fCalphax = P["fCalpha700"] / (2.0 - P["fCalpha700"])
    fCg0 = P["fCg700"] / (2.0 * P["fCg700"] - 1.0)
    month_vector = (np.arange(n_m) + month_i - 1) % 12 + 1

    Tmin_, Topt_, Tmax_ = P["Tmin"], P["Topt"], P["Tmax"]
    expo = (Tmax_ - Topt_) / (Topt_ - Tmin_)
    f_tmp = ((tave - Tmin_) / (Topt_ - Tmin_)) * ((Tmax_ - tave) / (Tmax_ - Topt_)) ** expo
    f_tmp = np.where((tave <= Tmin_) | (tave >= Tmax_), 0.0, f_tmp)
    tg_ = (tave + tmax) / 2
    f_tmp_gc = ((tg_ - Tmin_) / (Topt_ - Tmin_)) * ((Tmax_ - tg_) / (Tmax_ - Topt_)) ** expo
    f_tmp_gc = np.where((tg_ <= Tmin_) | (tg_ >= Tmax_), 0.0, f_tmp_gc)
    f_frost = 1.0 - P["kF"] * (frost / DAYS_IN_MONTH[month_vector - 1])
    f_calpha = fCalphax * co2 / (350.0 * (fCalphax - 1.0) + co2)
    f_cg = fCg0 / (1.0 + (fCg0 - 1.0) * co2 / 350.0)

    if soil_class > 0:
        SWconst, SWpower = 0.8 - 0.10 * soil_class, 11.0 - 2.0 * soil_class
    elif soil_class < 0:
        SWconst, SWpower = P["SWconst0"], P["SWpower0"]
    else:
        SWconst, SWpower = 999.0, P["SWpower0"]
    if asw_min > asw_max:
        asw_min = asw_max
    ASW = max(min(ASW, asw_max), asw_min)
    water_runoff_polled, poolFractn, Irrig = 0.0, 0.0, 0.0
    fN0 = 1.0 if P["fNn"] == 0 else P["fN0"]
    pfsPower = np.log(P["pFS20"] / P["pFS2"]) / np.log(20.0 / 2.0)
    pfsConst = P["pFS2"] / 2.0 ** pfsPower

    # ---- INITIALISATION (age dependent) ----
    age = (12.0 * (year_i - year_p) + month_i - month_p - 1.0 + np.arange(1, n_m + 1)) / 12.0
    age_m = age - 1.0 / 12.0
    age_m[0] = age[0]
    SLA = f_exp(age_m, P["SLA0"], P["SLA1"], P["tSLA"], 2.0)
    fracBB = f_exp(age_m, P["fracBB0"], P["fracBB1"], P["tBB"], 1.0)
    wood_density = f_exp(age_m, P["rho0"], P["rho1"], P["tRho"], 1.0)
    gammaN = f_exp(age, P["gammaN0"], P["gammaN1"], P["tgammaN"], P["ngammaN"])
    gammaF = f_exp_foliage(age_m, P["gammaF1"], P["gammaF0"], P["tgammaF"])
    if P["nAge"] == 0:
        f_age = np.ones(n_m)
    else:
        f_age = 1.0 / (1.0 + ((age_m / P["MaxAge"]) / P["rAge"]) ** P["nAge"])

    # ---- estado ----
    S = dict(stems_n=0.0, biom_stem=0.0, biom_foliage=0.0, biom_root=0.0, biom_foliage_debt=0.0,
             biom_tree=0.0, dbh=0.0, basal_area=0.0, height=0.0, lai=0.0, crown_length=0.0,
             crown_width=0.0, pFS=0.0, height_rel=0.0)

    def size_dist_correct(t):
        competition = wood_density[t] * S["basal_area"]
        h_rel = S["height"] / (S["height"] * S["stems_n"] / S["stems_n"])
        S["height_rel"] = h_rel
        dbh = (S["biom_tree"] / P["aWs"]) ** (1.0 / P["nWs"])
        S["dbh"] = dbh
        S["basal_area"] = dbh ** 2.0 / 4.0 * PI * S["stems_n"] / 10000.0
        if height_model == 1:
            S["height"] = P["aH"] * dbh ** P["nHB"] * competition ** P["nHC"]
            S["crown_length"] = (P["aHL"] * dbh ** P["nHLB"] * S["lai"] ** P["nHLL"] *
                                 competition ** P["nHLC"] * h_rel ** P["nHLrh"])
        elif height_model == 2:
            S["height"] = 1.3 + P["aH"] * np.exp(1.0) ** (-P["nHB"] / dbh) + P["nHC"] * competition * dbh
            S["crown_length"] = 1.3 + P["aHL"] * np.exp(1.0) ** (-P["nHLB"] / dbh) + P["nHLC"] * competition * dbh
        else:
            raise ValueError("height_model deve ser 1 ou 2")
        cw = (P["aK"] * dbh ** P["nKB"] * S["height"] ** P["nKH"] * competition ** P["nKC"] *
              h_rel ** P["nKrh"])
        S["crown_width"] = 0.0 if S["lai"] == 0 else cw
        S["pFS"] = pfsConst * dbh ** pfsPower
        if S["crown_length"] > S["height"]:
            S["crown_length"] = S["height"]

    def update_tree_lai(t):
        S["biom_tree"] = 0.0 if S["stems_n"] == 0 else S["biom_stem"] * 1000.0 / S["stems_n"]
        S["lai"] = S["biom_foliage"] * SLA[t] * 0.1

    def volume_now(t):
        if P["aV"] > 0:
            return (P["aV"] * S["dbh"] ** P["nVB"] * S["height"] ** P["nVH"] *
                    (S["dbh"] * S["dbh"] * S["height"]) ** P["nVBH"] * S["stems_n"])
        return S["biom_stem"] * (1.0 - fracBB[t]) / wood_density[t]

    rows = []
    month = month_i
    # ---- INITIALISATION (stand), ii = 1 ----
    t = 0
    if age[0] >= 0:
        S.update(stems_n=float(species["stems_n"]), biom_stem=float(species["biom_stem"]),
                 biom_foliage=float(species["biom_foliage"]), biom_root=float(species["biom_root"]))
    if f_dormant(month, leafgrow, leaffall):
        S["biom_foliage_debt"], S["biom_foliage"] = S["biom_foliage"], 0.0
    if age[0] >= 0:
        S["biom_tree"] = S["biom_stem"] * 1000.0 / S["stems_n"]
        S["dbh"] = (S["biom_tree"] / P["aWs"]) ** (1.0 / P["nWs"])
        S["basal_area"] = S["dbh"] ** 2.0 / 4.0 * PI * S["stems_n"] / 10000.0
        S["lai"] = S["biom_foliage"] * SLA[0] * 0.1
    competition = wood_density[0] * S["basal_area"]
    if height_model == 1:
        S["height"] = P["aH"] * S["dbh"] ** P["nHB"] * competition ** P["nHC"]
    else:
        S["height"] = 1.3 + P["aH"] * np.exp(1.0) ** (-P["nHB"] / S["dbh"]) + P["nHC"] * competition * S["dbh"]
    for _ in range(B_N):
        size_dist_correct(0)
    volume = volume_now(0)
    volume_cum = volume_old = volume
    volume_mai = volume_cum / age[0]
    volume_change = 0.0

    zero_flux = dict(gpp=0.0, npp_f=0.0, apar=0.0, alpha_c=0.0, f_vpd=0.0, f_sw=0.0, f_nutr=0.0,
                     f_phys=0.0, f_transp_scale=0.0, canopy_cover=0.0, transp_veg=0.0,
                     evapo_transp=0.0, prcp_interc=0.0, prcp_runoff=0.0, biom_loss_foliage=0.0,
                     biom_loss_root=0.0, biom_incr_foliage=0.0, biom_incr_root=0.0,
                     biom_incr_stem=0.0, mort_stress=0.0, mort_thinn=0.0,
                     wf_pre_defol=np.nan, biom_defol=0.0, defol_frac=0.0,
                     effic_loss=0.0, mort_induced=0.0, biom_mort_induced=0.0,
                     comp_ativa=0.0, comp_deficit=0.0, comp_U=1.0, comp_gc=1.0)
    F = dict(zero_flux)

    def record(t):
        rows.append(dict(
            date=(dates[t] + pd.offsets.MonthEnd(0)).date(), age=age[t], stems_n=S["stems_n"],
            basal_area=S["basal_area"], dbh=S["dbh"], height=S["height"], volume=volume,
            volume_mai=volume_mai, volume_change=volume_change, volume_cum=volume_cum,
            sla=SLA[t], lai=S["lai"], biom_stem=S["biom_stem"], biom_root=S["biom_root"],
            biom_foliage=S["biom_foliage"], biom_foliage_debt=S["biom_foliage_debt"],
            biom_tree=S["biom_tree"], wood_density=wood_density[t], fracBB=fracBB[t],
            f_age=f_age[t], f_tmp=f_tmp[t], f_frost=f_frost[t], f_calpha=f_calpha[t],
            gammaF=gammaF[t], asw=ASW, pFS=S["pFS"], **F))

    record(0)
    mort_stress = 0.0

    # ---- Monthly simulations, ii = 2..n_m ----
    for t in range(1, n_m):
        F = dict(zero_flux)
        month = month + 1
        if month > 12:
            month = 1
        b_cor = False
        if age[t] == 0.0:
            S.update(stems_n=float(species["stems_n"]), biom_stem=float(species["biom_stem"]),
                     biom_foliage=float(species["biom_foliage"]), biom_root=float(species["biom_root"]))
            b_cor = True
        dorm, dorm_prev = f_dormant(month, leafgrow, leaffall), f_dormant(month - 1, leafgrow, leaffall)
        if not dorm and dorm_prev:
            S["lai"] = S["biom_foliage_debt"] * SLA[t] * 0.1
            b_cor = True
        if dorm and not dorm_prev:
            S["biom_foliage_debt"], S["biom_foliage"], S["lai"] = S["biom_foliage"], 0.0, 0.0
            b_cor = True
        if b_cor:
            for _ in range(B_N):
                size_dist_correct(t)
            b_cor = False

        # ===== EXTENSÃO: evento de desfolha (início do mês, antes da luz) =====
        if defol[t] > 0.0 or (defoliation_events and dates[t].strftime("%Y-%m") in defoliation_events):
            wf_pre = S["biom_foliage"]
            removed = wf_pre * defol[t]
            S["biom_foliage"] = wf_pre - removed
            S["lai"] = S["biom_foliage"] * SLA[t] * 0.1
            F.update(wf_pre_defol=wf_pre, biom_defol=removed, defol_frac=defol[t])
            if comp is not None and removed > 0:
                wf_ref = max(wf_pre, wf_ref)
                t_ev = t
        # ===== EXTENSÃO v2: mortalidade induzida (início do mês) =====
        if mortind[t] > 0.0 and S["stems_n"] > 0:
            mk_ = mortind[t]
            rem_ = (S["biom_foliage"] + S["biom_root"] + S["biom_stem"]) * mk_
            for kk in ("biom_foliage", "biom_root", "biom_stem", "biom_foliage_debt"):
                S[kk] = S[kk] * (1.0 - mk_)
            dead_ = S["stems_n"] * mk_
            S["stems_n"] -= dead_
            update_tree_lai(t)
            for _ in range(B_N):
                size_dist_correct(t)
            F.update(mort_induced=dead_, biom_mort_induced=rem_)
        # =====================================================================

        comp_on = comp is not None and wf_ref > 0 and S["biom_foliage"] < wf_ref
        deficit = (1.0 - S["biom_foliage"] / wf_ref) if comp_on else 0.0
        if comp is not None and not comp_on:
            wf_ref = 0.0
        # Radiation and assimilation (s_light_3pgpjs)
        cc = 1.0
        if P["fullCanAge"] > 0 and age_m[t] < P["fullCanAge"]:
            cc = (age_m[t] + 0.01) / P["fullCanAge"]
        light_int = 1.0 - np.exp(-P["k"] * S["lai"] / cc)
        apar = srad[t] * DAYS_IN_MONTH[month - 1] * light_int * cc
        vpd_sp = vpd_day[t]

        f_vpd = np.exp(-P["CoeffCond"] * vpd_sp)
        f_sw = 1.0 / (1.0 + ((1.0 - ASW / asw_max) / SWconst) ** SWpower)
        f_nutr = 1.0 if P["fNn"] == 0 else 1.0 - (1.0 - fN0) * (1.0 - fertility) ** P["fNn"]
        f_phys = min(f_vpd, f_sw) * f_age[t]
        f_tmp_gc_t = 1.0  # phys_model = 1

        alpha_c = P["alphaCx"] * f_nutr * f_tmp[t] * f_frost[t] * f_calpha[t] * f_phys
        if S["lai"] == 0:
            alpha_c = 0.0
        if effic[t] > 0.0:  # EXTENSÃO v2: dano que reduz a eficiência sem remover folhas
            alpha_c = alpha_c * (1.0 - effic[t])
            F.update(effic_loss=effic[t])
        U_ef = 1.0
        if comp_on and alpha_c > 0 and (comp["u_meses"] is None or t - t_ev < comp["u_meses"]):  # EXTENSÃO v3: aumento da fotossíntese das folhas remanescentes
            U_ef = 1.0 + (comp["U"] - 1.0) * f_sw
            alpha_c = alpha_c * U_ef
        epsilon = P["gDM_mol"] * P["molPAR_MJ"] * alpha_c
        GPP = epsilon * apar / 100.0
        NPP = GPP * P["y"]

        # Water balance
        lai_total = S["lai"]
        lai_per = 0.0 if lai_total == 0 else S["lai"] / lai_total
        gC = P["MaxCond"]
        if lai_total <= P["LAIgcx"]:
            gC = P["MinCond"] + (P["MaxCond"] - P["MinCond"]) * lai_total / P["LAIgcx"]
        conduct_canopy = gC * lai_per * f_phys * f_tmp_gc_t * f_cg[t]
        gc_fac = 1.0
        if comp_on and comp["gam"] > 0 and gC > 0:  # EXTENSÃO v3: maior condutância por área foliar remanescente
            lai_ref = wf_ref * SLA[t] * 0.1
            gC_ref = P["MaxCond"] if lai_ref > P["LAIgcx"] else P["MinCond"] + (P["MaxCond"] - P["MinCond"]) * lai_ref / P["LAIgcx"]
            gc_fac = min((gC_ref / gC) ** comp["gam"], GC_CAP)
            conduct_canopy = conduct_canopy * gc_fac
        if vpd_sp == 0:
            transp = 0.0
        else:
            dl = day_length[month - 1]
            net_rad = P["Qa"] + P["Qb"] * (srad[t] * 10.0 ** 6.0 / dl)
            def_term = RHO_AIR * LAMBDA * (VPD_CONV * vpd_sp) * P["BLcond"]
            div = conduct_canopy * (1.0 + E20) + P["BLcond"]
            transp = DAYS_IN_MONTH[month - 1] * conduct_canopy * (E20 * net_rad + def_term) / div / LAMBDA * dl
            transp = max(0.0, transp)
        transp_total = transp
        interc_fract = P["MaxIntcptn"]
        if P["LAImaxIntcptn"] > 0:
            interc_fract = P["MaxIntcptn"] * min(1.0, lai_total / P["LAImaxIntcptn"]) * lai_per
        prcp_interc = prcp[t] * interc_fract
        ASW = ASW + prcp[t] + (100.0 * Irrig / 12.0) + water_runoff_polled
        evapo_transp = min(ASW, transp_total + prcp_interc)
        excessSW = max(ASW - evapo_transp - asw_max, 0.0)
        ASW = ASW - evapo_transp - excessSW
        water_runoff_polled = poolFractn * excessSW
        prcp_runoff = (1.0 - poolFractn) * excessSW
        if ASW < asw_min:
            ASW = asw_min
        if (transp_total + prcp_interc) == 0:
            f_transp_scale = 1.0
        else:
            f_transp_scale = evapo_transp / (transp_total + prcp_interc)
        GPP *= f_transp_scale
        NPP *= f_transp_scale
        NPP_f = NPP
        if transp_total > 0 and f_transp_scale < 1:
            transp = (evapo_transp - prcp_interc) / transp_total * transp

        # Biomass increment and loss
        m = P["m0"] + (1.0 - P["m0"]) * fertility
        fr_root = P["pRx"] * P["pRn"] / (P["pRn"] + (P["pRx"] - P["pRn"]) * f_phys * m)
        fr_stem = (1.0 - fr_root) / (1.0 + S["pFS"])
        fr_fol = 1.0 - fr_root - fr_stem
        if comp_on and comp["a"] > 0:  # EXTENSÃO v3: partição desviada para folhas durante o déficit
            mv = comp["a"] * deficit
            fr_fol = fr_fol + mv * (fr_stem + fr_root)
            fr_stem, fr_root = fr_stem * (1.0 - mv), fr_root * (1.0 - mv)
        if dorm:
            loss_f = 0.0 if dorm_prev else S["biom_foliage_debt"]
            loss_r = inc_f = inc_r = inc_s = 0.0
        else:
            if S["biom_foliage"] == 0.0:
                S["biom_foliage"] = S["biom_foliage_debt"]
            if NPP >= S["biom_foliage_debt"]:
                NPP = NPP - S["biom_foliage_debt"]
                S["biom_foliage_debt"] = 0.0
            else:
                S["biom_foliage_debt"] = S["biom_foliage_debt"] - NPP
                NPP = 0.0
            loss_f = gammaF[t] * S["biom_foliage"]
            loss_r = P["gammaR"] * S["biom_root"]
            inc_f, inc_r, inc_s = NPP * fr_fol, NPP * fr_root, NPP * fr_stem
            S["biom_foliage"] = S["biom_foliage"] + inc_f - loss_f
            S["biom_root"] = S["biom_root"] + inc_r - loss_r
            S["biom_stem"] = S["biom_stem"] + inc_s

        update_tree_lai(t)
        for _ in range(B_N):
            size_dist_correct(t)
        volume = volume_now(t)
        volume_change = volume - volume_old
        if S["lai"] == 0 or volume_change <= 0:
            volume_change = 0.0
        volume_cum = volume_cum + volume_change
        volume_old = volume
        volume_mai = volume_cum / age[t]

        # Mortality — stress related
        if not dorm:
            if gammaN[t] > 0:
                mort_stress = min(gammaN[t] * S["stems_n"] / 12.0 / 100.0, S["stems_n"])
                for kk, mk in (("biom_foliage", "mF"), ("biom_root", "mR"), ("biom_stem", "mS")):
                    S[kk] = S[kk] - P[mk] * mort_stress * (S[kk] / S["stems_n"])
                S["stems_n"] -= mort_stress
                b_cor = True
        else:
            mort_stress = 0.0
        if b_cor:
            update_tree_lai(t)
            for _ in range(B_N):
                size_dist_correct(t)
            b_cor = False

        # Mortality — self-thinning
        ba_prop = S["basal_area"] / S["basal_area"]
        stems_n_ha = S["stems_n"] / ba_prop
        biom_tree_max = P["wSx1000"] * (1000.0 / stems_n_ha) ** P["thinPower"]
        mort_thinn = 0.0
        if not dorm:
            if biom_tree_max < S["biom_tree"]:
                mort_thinn = f_get_mortality(stems_n_ha, S["biom_stem"] / ba_prop, P["mS"],
                                             P["wSx1000"], P["thinPower"]) * ba_prop
                if mort_thinn < S["stems_n"]:
                    for kk, mk in (("biom_foliage", "mF"), ("biom_root", "mR"), ("biom_stem", "mS")):
                        S[kk] = S[kk] - P[mk] * mort_thinn * (S[kk] / S["stems_n"])
                    S["stems_n"] -= mort_thinn
                else:
                    S.update(biom_foliage=0.0, biom_root=0.0, biom_stem=0.0, stems_n=0.0)
                b_cor = True
        if b_cor:
            update_tree_lai(t)
            for _ in range(B_N):
                size_dist_correct(t)

        F.update(gpp=GPP, npp_f=NPP_f, apar=apar, alpha_c=alpha_c, f_vpd=f_vpd, f_sw=f_sw,
                 f_nutr=f_nutr, f_phys=f_phys, f_transp_scale=f_transp_scale, canopy_cover=cc,
                 transp_veg=transp, evapo_transp=evapo_transp, prcp_interc=prcp_interc,
                 prcp_runoff=prcp_runoff, biom_loss_foliage=loss_f, biom_loss_root=loss_r,
                 biom_incr_foliage=inc_f, biom_incr_root=inc_r, biom_incr_stem=inc_s,
                 mort_stress=mort_stress, mort_thinn=mort_thinn,
                 comp_ativa=float(comp_on), comp_deficit=deficit, comp_U=U_ef, comp_gc=gc_fac)
        record(t)

    return pd.DataFrame(rows)
```

## experimentos/run_experimentos.py

```python
#!/usr/bin/env python3
"""
Executa a matriz computacional (E1–E6) no port verificado do r3PG (3-PGpjs) com o módulo de desfolha.
Saídas em experimentos/saida/: matriz_tratamentos.csv, mensal.csv.gz, config_execucao.json.

CONVENÇÃO TEMPORAL (única):
  * plantio hipotético: 2015-01 (todos os materiais);
  * A1 (Caldeira) inicializa aos 12 meses (from = 2016-01); C* (Borges) aos 3 meses (from = 2015-04),
    cada um com as biomassas iniciais publicadas na sua fonte;
  * fim: 2023-01 (idade 96 meses) = mês 84 da simulação de referência (A1);
  * "mês k" = mês k da simulação de referência = data 2016-01 + k meses = idade 12 + k meses;
  * pulso único: k = 12 (2017-01, idade 24 meses, estação chuvosa); recorrente: k = 12 e 48 (2020-01);
  * evento aplicado no INÍCIO do passo mensal, antes da interceptação de luz (módulo verificado).
SOLO:
  * ASWmax_ref = 190,6 mm (Indianópolis, 0–200 cm a 33 kPa; planilha 01_PARAMETROS p_ASWmax_33);
    níveis W = 25/50/75/100 % de ASWmax_ref; ASW0 = ASWmax (perfil cheio no início, janeiro);
  * FR: S100 = FR original de cada parametrização (A1 0,8; Borges 0,9); S25 = 0,5483 = FR para
    CTCe = 0 na função de Caldeira 2020 §2.10.4 (Alvares 2011), limite inferior admissível dessa função;
    S50/S75 = pontos equidistantes. Níveis ORDINAIS, não equivalem a 25–100 % de produtividade.
  * E2 exploratório: FR = 0,2…1,0 (abaixo de 0,5483 fica fora da faixa da função de Caldeira).
"""
import itertools, json, platform, sys, time
from multiprocessing import Pool
from pathlib import Path
import numpy as np
import pandas as pd

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI)); sys.path.insert(0, str(AQUI.parent / "modelo"))
from clones import MATERIAIS, params  # noqa: E402
from clima import SITIOS, clima_mensal  # noqa: E402
from threepg_pjs import run_3pg_pjs  # noqa: E402

SAIDA = AQUI / "saida"
ASW_REF = 190.6
FR_MIN_CTCE0 = 0.5483
PLANTIO = "2015-01"
FIM = "2023-01"
INICIO = {"A1": "2016-01"}  # Borges: 2015-04
EVENTOS = {"P1": ["2017-01"], "P2": ["2017-01", "2020-01"],
           "PA": [f"{a}-01" for a in range(2017, 2023)],          # anual: jan/2017 … jan/2022 (6 pulsos)
           "EA": ["2017-04"], "EJ": ["2017-07"], "EO": ["2017-10"]}  # épocas: abril, julho, outubro
# SOLO LOCAL (fontes secundárias; ver solos_fontes/SOLOS_LOCAIS.md)
SITIOS_MATRIZ = ["IND", "TB", "IMP"]  # matriz principal: os três locais originais (os locais por bioma rodam em run_biomas.py)
SOLO_LOCAL = {"IND": 215.0,   # TECHS sítio 9 (Estrela do Sul-MG, ~35 km), CAD 0–2 m (Stape) — Binkley et al. 2017, Tab. 2
              "TB": 214.0,    # TECHS sítio 22 (Telêmaco Borba-PR), CAD 0–2 m (Stape) — Binkley et al. 2017, Tab. 2
              "IMP": 210.0}   # SoilGrids 2.0 (7 pontos a ~9 km) + PTF-ZARC (Teixeira et al. 2021), 0–2 m
CAL_LOCAL = ["P1", "P2", "PA", "EA", "EJ", "EO"]
DEFOL = [0.0, 0.25, 0.50, 0.95]
NIVEIS = [25, 50, 75, 100]
MAT_PRINCIPAIS = ["A1", "C5", "C2", "C4"]
MAT_COMPLEMENTARES = ["C1", "C3"]


def fr_nivel(mat, nivel):
    ref = MATERIAIS[mat]["FR_ref"]
    j = NIVEIS.index(nivel)
    return round(FR_MIN_CTCE0 + j / 3 * (ref - FR_MIN_CTCE0), 4)


def linha(sitio, mat, wn, fr, frrot, d, cal, exp, asw=None):
    wrot = "LOC" if asw is not None else wn
    pid = f"{sitio}_{mat}_W{wrot}_{frrot}_D{int(round(d*100)):02d}_{cal if d > 0 else 'CTRL'}"
    return dict(id=pid, experimento=exp, sitio=sitio, material=mat, nivel_agua=wrot,
                asw_max=round(asw if asw is not None else ASW_REF * wn / 100, 3),
                nivel_FR=frrot, FR=fr, desfolha=d, calendario=cal if d > 0 else "CTRL",
                eventos=";".join(EVENTOS[cal]) if d > 0 else "", plantio=PLANTIO,
                inicio=INICIO.get(mat, "2015-04"), fim=FIM,
                apto_analise_principal=not (sitio == "IMP" and mat == "A1"),
                modelo="r3PG v0.1.7 3-PGpjs (port Python verificado) + módulo de desfolha v1")


def montar_matriz():
    L = []
    for s, m, wn, fn in itertools.product(SITIOS_MATRIZ, MAT_PRINCIPAIS, NIVEIS, NIVEIS):
        fr = fr_nivel(m, fn)
        L.append(linha(s, m, wn, fr, f"F{fn}", 0.0, "P1", "E1-E6"))
        for d, cal in itertools.product(DEFOL[1:], ["P1", "P2"]):
            L.append(linha(s, m, wn, fr, f"F{fn}", d, cal, "E1-E6"))
    for s, m, fr in itertools.product(SITIOS_MATRIZ, MAT_PRINCIPAIS, [0.2, 0.4, 0.6, 0.8, 1.0]):  # E2 exploratório
        for d in (0.0, 0.50):
            L.append(linha(s, m, 100, fr, f"FX{int(fr*100):03d}", d, "P1", "E2x"))
    for m, n in itertools.product(MAT_COMPLEMENTARES, NIVEIS):  # complementares, Indianópolis, solo combinado
        for d in DEFOL:
            L.append(linha("IND", m, n, fr_nivel(m, n), f"F{n}", d, "P1", "COMPL"))
    for s, m, fn in itertools.product(SITIOS_MATRIZ, MAT_PRINCIPAIS, NIVEIS):  # E7–E8: solo local, frequência anual e épocas
        fr = fr_nivel(m, fn)
        L.append(linha(s, m, None, fr, f"F{fn}", 0.0, "P1", "LOCAL", asw=SOLO_LOCAL[s]))
        for d, cal in itertools.product(DEFOL[1:], CAL_LOCAL):
            L.append(linha(s, m, None, fr, f"F{fn}", d, cal, "LOCAL", asw=SOLO_LOCAL[s]))
    M = pd.DataFrame(L).drop_duplicates("id").reset_index(drop=True)
    assert M.id.is_unique
    return M


_CLIMA = {}


def _clima(s):
    if s not in _CLIMA:
        _CLIMA[s] = clima_mensal(s)
    return _CLIMA[s]


def rodar(r):
    r = dict(r)
    mat = r["material"]; M = MATERIAIS[mat]
    site = dict(latitude=SITIOS[r["sitio"]]["lat"], altitude=0, soil_class=-1, asw_i=r["asw_max"], asw_min=0.0,
                asw_max=r["asw_max"], **{"from": r["inicio"], "to": r["fim"]})
    sp = dict(planted=r["plantio"], fertility=r["FR"], stems_n=10000 / 9,
              biom_stem=M["WS0"], biom_root=M["WR0"], biom_foliage=M["WF0"])
    ev = {e: r["desfolha"] for e in r["eventos"].split(";")} if r["eventos"] else None
    o = run_3pg_pjs(site, sp, _clima(r["sitio"]), params(mat), defoliation_events=ev)
    o.insert(0, "id", r["id"])
    o["idade_meses"] = (o.age * 12).round(6)
    o["mes_ref"] = (o.idade_meses - 12).round(6)          # mês k da simulação de referência
    o["biom_total"] = o.biom_stem + o.biom_foliage + o.biom_root
    o["lai_pos_defol"] = np.where(o.biom_defol > 0, (o.wf_pre_defol - o.biom_defol) * o.sla * 0.1, np.nan)
    return o


if __name__ == "__main__":
    SAIDA.mkdir(exist_ok=True)
    M = montar_matriz(); M.to_csv(SAIDA / "matriz_tratamentos.csv", index=False)
    t0 = time.time()
    with Pool(8) as p:
        res = p.map(rodar, M.to_dict("records"), chunksize=16)
    D = pd.concat(res, ignore_index=True)
    D.to_csv(SAIDA / "mensal.csv.gz", index=False, compression="gzip")
    json.dump(dict(n_tratamentos=len(M), n_linhas=len(D), segundos=round(time.time() - t0, 1),
                   python=platform.python_version(), numpy=np.__version__, pandas=pd.__version__,
                   asw_ref=ASW_REF, fr_min=FR_MIN_CTCE0, eventos=EVENTOS, plantio=PLANTIO, fim=FIM),
              open(SAIDA / "config_execucao.json", "w"), indent=2, ensure_ascii=False)
    print(len(M), "tratamentos;", len(D), "linhas;", round(time.time() - t0, 1), "s")
    print(M.groupby(["experimento"]).size().to_string())
```

## experimentos/indicadores.py

```python
#!/usr/bin/env python3
"""Indicadores tratamento × controle (mesmo sítio, material, água, FR; só a desfolha muda).
Critérios operacionais (definidos ANTES do cálculo):
  * perda relativa (%) = 100·(1 − trat/ctrl), no fim do mês k da simulação de referência;
  * recuperação ABSOLUTA: nº de meses após o evento até Wf_trat >= Wf imediatamente antes do evento;
  * recuperação RELATIVA: nº de meses após o evento até Wf_trat/Wf_ctrl >= 0,95;
    (para P2, a 1ª recuperação é censurada se não ocorrer antes do 2º evento);
    0 = recupera no próprio mês do evento; NaN = não recupera até o fim (censurado);
  * perda acumulada de NPP: Σ(NPP_ctrl − NPP_trat) do mês do 1º evento ao fim (t/ha) e % do Σ NPP_ctrl;
  * disponibilidade hídrica: 100·(1 − média ASW_trat / média ASW_ctrl) no mesmo intervalo
    (valor NEGATIVO = solo mais úmido no tratamento).
"""
from pathlib import Path
import numpy as np
import pandas as pd

AQUI = Path(__file__).resolve().parent
S = AQUI / "saida"
KS = [12, 24, 48, 60, 72, 84]
VARS = {"biom_foliage": "Wf", "biom_stem": "Ws", "biom_total": "Wtotal", "lai": "LAI", "dbh": "DAP",
        "height": "altura", "volume": "volume"}


def carregar():
    M = pd.read_csv(S / "matriz_tratamentos.csv")
    cols = ["id", "date", "mes_ref", "idade_meses", "biom_foliage", "biom_stem", "biom_root", "biom_total", "lai",
            "dbh", "height", "volume", "npp_f", "gpp", "apar", "asw", "f_sw", "stems_n", "biom_defol",
            "wf_pre_defol", "lai_pos_defol", "biom_incr_foliage", "biom_incr_stem", "biom_incr_root"]
    D = pd.read_csv(S / "mensal.csv.gz", usecols=cols)
    D["mes_ref"] = D.mes_ref.round().astype(int)
    return M, D


def chave(M):
    return M.sitio + "|" + M.material + "|" + M.nivel_agua.astype(str) + "|" + M.nivel_FR + "|" + M.experimento


def calcular(M, D):
    M = M.copy(); M["grupo"] = chave(M)
    ctrl_id = M[M.desfolha == 0].set_index("grupo").id
    G = {i: g.set_index("mes_ref") for i, g in D.groupby("id")}
    linhas = []
    for r in M[M.desfolha > 0].itertuples():
        t, c = G[r.id], G[ctrl_id[r.grupo]]
        ev = [int(round((pd.Timestamp(e + "-01") - pd.Timestamp("2016-01-01")).days / 30.4375)) for e in r.eventos.split(";")]
        e1 = ev[0]; fim2 = ev[1] if len(ev) > 1 else None; fim3 = ev[2] if len(ev) > 2 else None
        out = dict(id=r.id, sitio=r.sitio, material=r.material, nivel_agua=r.nivel_agua, asw_max=r.asw_max,
                   n_eventos=len(ev), mes_evento=int(r.eventos.split(";")[0][5:7]), nivel_FR=r.nivel_FR, FR=r.FR,
                   desfolha=r.desfolha, calendario=r.calendario, experimento=r.experimento,
                   apto_analise_principal=r.apto_analise_principal)
        for k in KS:
            for v, rot in VARS.items():
                a, b = t.at[k, v], c.at[k, v]
                out[f"perda_{rot}_k{k}"] = 100 * (1 - a / b) if b > 0 else np.nan
        # evento 1: registro
        out["Wf_pre_ev1"] = t.at[e1, "wf_pre_defol"]; out["Wf_pos_ev1"] = t.at[e1, "wf_pre_defol"] - t.at[e1, "biom_defol"]
        out["biomassa_removida_total"] = t.biom_defol.sum()
        out["LAI_pre_ev1"] = t.at[e1 - 1, "lai"]; out["LAI_pos_ev1"] = t.at[e1, "lai_pos_defol"]
        out["APAR_ev1_trat"] = t.at[e1, "apar"]; out["APAR_ev1_ctrl"] = c.at[e1, "apar"]
        # recuperação
        janela = range(e1, (fim2 if fim2 else max(t.index) + 1))
        wf_pre = t.at[e1, "wf_pre_defol"]
        ab = next((m - e1 for m in janela if t.at[m, "biom_foliage"] >= wf_pre), np.nan)
        rel = next((m - e1 for m in janela if t.at[m, "biom_foliage"] / c.at[m, "biom_foliage"] >= 0.95), np.nan)
        out["recup_abs_meses_ev1"] = ab; out["recup_rel95_meses_ev1"] = rel
        if fim2:
            wf2 = t.at[fim2, "wf_pre_defol"]
            j2 = range(fim2, fim3 if fim3 else max(t.index) + 1)
            out["recup_abs_meses_ev2"] = next((m - fim2 for m in j2 if t.at[m, "biom_foliage"] >= wf2), np.nan)
            out["recup_rel95_meses_ev2"] = next((m - fim2 for m in j2
                                                 if t.at[m, "biom_foliage"] / c.at[m, "biom_foliage"] >= 0.95), np.nan)
        post = slice(e1, max(t.index))
        dn = (c.loc[post, "npp_f"] - t.loc[post, "npp_f"])
        out["perda_NPP_acum_tha"] = dn.sum(); out["perda_NPP_acum_pct"] = 100 * dn.sum() / c.loc[post, "npp_f"].sum()
        out["meses_NPP_trat_maior_ctrl"] = int((dn < -1e-9).sum())
        out["reducao_ASW_media_pct"] = 100 * (1 - t.loc[post, "asw"].mean() / c.loc[post, "asw"].mean())
        out["fSW_medio_trat"] = t.loc[post, "f_sw"].mean(); out["fSW_medio_ctrl"] = c.loc[post, "f_sw"].mean()
        out["arvores_final_trat"] = t.at[84, "stems_n"]; out["arvores_final_ctrl"] = c.at[84, "stems_n"]
        out["volume_k72_ctrl"] = c.at[72, "volume"]; out["volume_k72_trat"] = t.at[72, "volume"]
        out["LAI_max_ctrl"] = c.lai.max()
        linhas.append(out)
    return pd.DataFrame(linhas)


if __name__ == "__main__":
    M, D = carregar()
    R = calcular(M, D)
    R.to_csv(S / "indicadores_por_tratamento.csv", index=False)
    # tabela longa de perdas por idade
    long = []
    for k in KS:
        for rot in VARS.values():
            sub = R[["id", "sitio", "material", "nivel_agua", "nivel_FR", "desfolha", "calendario", "experimento",
                     "apto_analise_principal", f"perda_{rot}_k{k}"]].rename(columns={f"perda_{rot}_k{k}": "perda_pct"})
            sub.insert(1, "variavel", rot); sub.insert(2, "mes_ref", k); sub.insert(3, "idade_meses", 12 + k)
            long.append(sub)
    pd.concat(long).to_csv(S / "perdas_por_idade_longo.csv", index=False)
    print(len(R), "tratamentos com desfolha avaliados")
```

## ferramentas/pipeline.py

```python
"""Pipeline único do TCC II. Cada etapa é um comando; `tudo` roda na ordem. Ao final de cada etapa bem-sucedida,
regenera a passagem de bastão e faz commit (se houver git).

Uso: python3 ferramentas/pipeline.py <etapa> [<etapa> ...]
Etapas: verificar, testes, calibracao, experimentos, indicadores, analises, danos, auditoria, tcc, plataforma, passagem, tudo
"""
import subprocess, sys, time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PY = sys.executable
ETAPAS = {
    "verificar": [[PY, "-c", "import numpy, pandas, sklearn; print('python ok')"], ["node", "--version"]],
    "testes": [[PY, "-m", "pytest", "-q", "modelo/testes"]],
    "calibracao": [[PY, "calibrar.py", "0.999"], [PY, "calibrar.py", "0.99"], [PY, "calibrar_gamma.py"], [PY, "validacao_cruzada.py"],
                   [PY, "auditoria_calibracao.py"], [PY, "testes_adicionais.py"], [PY, "validacao_globulus.py"], [PY, "teste_oliveira2014.py"]],
    "experimentos": [[PY, "experimentos/run_experimentos.py"], [PY, "experimentos/controles.py"]],
    "indicadores": [[PY, "experimentos/indicadores.py"]],
    "analises": [[PY, "experimentos/analise.py"], [PY, "experimentos/estatisticas.py"],
                 [PY, "experimentos/validacao_kfold.py"], [PY, "experimentos/rf_figuras.py"]],
    "danos": [[PY, "experimentos/danos_v2.py"]],
    "biomas": [[PY, "experimentos/run_biomas.py"], [PY, "experimentos/rf_biomas.py"], [PY, "experimentos/morris_danos_biomas.py"]],
    "possibilidades": [[PY, "experimentos/possibilidades.py"], [PY, "experimentos/possibilidades_analise.py"]],
    "tabelas": [[PY, "tcc_docx/tabelas_dados.py"], ["node", "plataforma/extrair_material_tcc.js"], [PY, "plataforma/material_tcc.py"], [PY, "experimentos/figuras_novas.py"]],
    "auditoria": [[PY, "auditoria_final/auditar_numeros.py"]],
    "tcc": [["node", "gerar.js", "paginas.json"], ["node", "../ferramentas/conferir_texto_auditoria.js"]],
    "plataforma": [[PY, "plataforma/sincronizar_dados.py"], [PY, "plataforma/verificacao/comparar.py"], [PY, "plataforma/construir.py"]],
    "passagem": [[PY, "ferramentas/gerar_passagem.py"]],
}
CWD = {"calibracao": RAIZ / "calibracao", "tcc": RAIZ / "tcc_docx"}
ORDEM = ["verificar", "testes", "calibracao", "experimentos", "indicadores", "analises", "danos", "biomas", "possibilidades", "tabelas", "plataforma", "auditoria", "tcc"]


def commit(msg):
    if (RAIZ / ".git").exists():
        subprocess.run(["git", "-C", str(RAIZ), "add", "-A"], capture_output=True)
        subprocess.run(["git", "-C", str(RAIZ), "commit", "-q", "-m", msg], capture_output=True)
        # salva no GitHub (repositório privado Akademia); falha de rede não interrompe o trabalho
        r = subprocess.run(["git", "-C", str(RAIZ), "push", "-q", "origin", "HEAD:main"], capture_output=True, text=True, timeout=600)
        print("[git] enviado ao GitHub" if r.returncode == 0 else f"[git] push falhou (fica salvo localmente): {r.stderr.strip()[:200]}")


def rodar(etapa):
    t0 = time.time()
    for cmd in ETAPAS[etapa]:
        print(f"[{etapa}] $ {' '.join(cmd)}", flush=True)
        r = subprocess.run(cmd, cwd=CWD.get(etapa, RAIZ))
        if r.returncode != 0:
            print(f"[{etapa}] FALHOU (código {r.returncode}). A passagem de bastão foi atualizada com a falha registrada.")
            (RAIZ / "memoria/contexto_ativo.md").open("a", encoding="utf8").write(
                f"\n- FALHA na etapa `{etapa}` ({time.strftime('%d/%m %H:%M')}): comando `{' '.join(cmd)}`.\n")
            subprocess.run([PY, "ferramentas/gerar_passagem.py"], cwd=RAIZ)
            sys.exit(r.returncode)
    print(f"[{etapa}] ok em {time.time() - t0:.0f} s")
    if etapa != "passagem":
        subprocess.run([PY, "ferramentas/gerar_passagem.py"], cwd=RAIZ)
        commit(f"pipeline: etapa {etapa} concluída")


if __name__ == "__main__":
    pedidas = sys.argv[1:] or ["verificar"]
    for e in (ORDEM if pedidas == ["tudo"] else pedidas):
        if e not in ETAPAS:
            sys.exit(f"Etapa desconhecida: {e}. Opções: {', '.join(ETAPAS)}, tudo")
        rodar(e)
```

## solos_fontes/SOLOS_LOCAIS.md

```markdown
# Solo local de cada sítio: fontes secundárias e valores adotados

| Sítio | ASWmax adotado (0–2 m) | Fonte do valor adotado | Verificações cruzadas |
|---|---|---|---|
| Indianópolis-MG | 215 mm | Binkley et al. (2017), Tab. 2: TECHS sítio 9, Estrela do Sul-MG (−18,73; −47,92; ~35 km de Indianópolis). Latossolo (Oxisol), argila 80%, silte 9%, areia 11% (0–40 cm). CAD 0–2 m por Stape et al. (2004). | PTF-ZARC (Teixeira et al., 2021) com a textura do TECHS 9: 160 mm. SoilGrids 2.0 + PTF-ZARC (8 pontos a ~9 km): 209 mm (205–215). Planilha do projeto: 190,6 mm (33 kPa) e 310,9 mm (10 kPa). |
| Telêmaco Borba-PR | 214 mm | Binkley et al. (2017), Tab. 2: TECHS sítio 22, Telêmaco Borba-PR (Latossolo; argila 56%, silte 23%, areia 21%). CAD 0–2 m por Stape et al. (2004). | PTF-ZARC com a textura do TECHS 22: 213 mm. SoilGrids + PTF-ZARC: 231 mm (229–237). |
| Imperatriz-MA | 210 mm | SoilGrids 2.0 (Poggio et al., 2021), média de 7 pontos a ~9 km da sede, textura de 0–200 cm (argila média 35%) + PTF-ZARC (Teixeira et al., 2021, Eq. 9). | Nenhum sítio TECHS próximo. Os mais próximos (Urbano Santos-MA; Brejinho de Nazaré-TO) ficam a mais de 450 km e têm solos arenosos (Entisol). |

## Fertilidade
- **TECHS 9 (perto de IND):** soma de bases (K + Ca + Mg) = 3,8 mmolc dm⁻³. Pela função FR(CTCe) de Caldeira et al. (2020), FR ≥ 0,59. O Al trocável não foi publicado, então esse valor é um limite inferior.
- **TECHS 22 (TB):** soma de bases = 52,3 mmolc dm⁻³. FR(CTCe) = 1,09, limitado a 1,0.
- **IMP:** não há CTCe publicada. A CTC a pH 7 do SoilGrids não substitui a CTCe.
- **Decisão:** o FR local não foi imposto. Mantiveram-se os quatro níveis ordinais (F25–F100), que cobrem o intervalo 0,55–0,80/0,90. A condição de referência é F100, o FR usado nas calibrações originais com plantios adubados (todos os sítios TECHS foram adubados intensivamente).

## Arquivos
- `soilgrids_vizinhanca.json`, `soilgrids_pontos.csv`, `asw_ptfzarc_por_ponto.csv`
- `teixeira2021_zarc.pdf` (Equação 9)
- `binkley2017.pdf` (Tabelas 1 e 2; A1 em TB: 34 Mg ha⁻¹ ano⁻¹ de lenho entre 2 e 3 anos, IAF 3,8)
- `campoe2020.pdf`
```

## Não incluído (orçamento)
- nada
