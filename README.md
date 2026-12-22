# Rolê RMC

Shows, bailes, festas, comida e lugares em Campinas e região, atualizado duas vezes por dia.

**Criado por lobato.tecnologia.**

- 📲 **Baixar o app (Android):** [RoleRMC.apk](https://github.com/Carlinnn-crs/role-rmc/releases/latest/download/RoleRMC.apk)
- 🌐 **Abrir no navegador:** https://carlinnn-crs.github.io/role-rmc/

## Como funciona

- `web/` é o site do app. A tarefa automática atualiza `web/index.html` duas vezes por dia, e o workflow **Site do app** publica a pasta no GitHub Pages (branch `gh-pages`).
- `android/` é o app Android: uma tela cheia que abre o site, então o conteúdo novo aparece sem precisar atualizar o app. O workflow **App Android** gera o `RoleRMC.apk` (instalação direta) e publica em *Releases*.
- `tools/sync.py` converte a página do Claude na página do app (ícones, tela de abertura e aviso "Baixe o app").

Para atualizar o site à mão: `python3 tools/sync.py pagina.html web/index.html` e faça commit.
