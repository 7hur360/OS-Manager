# SGAT — Sistema de Gestão de Assistência Técnica

## Identidade
- **Nome do sistema:** TechFix Informática
- **Cor primária:** #0B3D91

## Integrantes
- Ana Souza — interface e validações
- Bruno Lima — classe OrdemServico e indicadores
- Carla Mendes — testes e documentação

## Descrição
Aplicação desktop em Python/Tkinter para registrar, consultar e
acompanhar ordens de serviço de uma assistência técnica.

## Funcionalidades
- Cadastro com numeração automática (nunca reutilizada)
- Listagem e pesquisa por nome ou número
- Alteração de situação (Pendente → Em andamento → Concluído → Entregue)
- Remoção com confirmação
- Indicadores e controle financeiro em tempo real
- Mensagens de erro/sucesso na própria interface

## Como executar
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt   # vazio (apenas stdlib)
python main.py