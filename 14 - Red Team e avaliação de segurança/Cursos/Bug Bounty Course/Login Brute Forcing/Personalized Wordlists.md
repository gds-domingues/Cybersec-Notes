---
tipo: curso
notion_id: 1c3b843c69aa817c9464ec7c764d7f76
fonte_url: https://app.notion.com/p/1c3b843c69aa817c9464ec7c764d7f76
titulo_original: Personalized Wordlists
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Login Brute Forcing
- Login Brute Notes
tags_originais:
- Service Authentication Attacks
ultima_edicao_origem: '2025-03-27T17:41:19.110Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/autenticacao
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Login Brute Forcing/Login Brute Notes/Personalized Wordlists 1c3b843c69aa817c9464ec7c764d7f76.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: Bug Bounty Course
modulo: Login Brute Forcing
---
# Personalized Wordlists

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Login Brute Forcing|Bug Bounty Course]]

Tags: Service Authentication Attacks
Página: 8

### Criação de Listas de Palavras Personalizadas para Ataques

Para criar uma lista de palavras personalizada com base nas informações de uma pessoa, você pode usar ferramentas específicas para gerar uma lista que considera detalhes pessoais e padrões comuns. Aqui está um guia sobre como fazer isso:

### 1. **Criando uma Lista de Palavras Personalizada com CUPP**

O CUPP (Common User Passwords Profiler) é uma ferramenta útil para criar listas de senhas personalizadas com base em informações pessoais.

**Passos para usar o CUPP:**

1. **Inicie o CUPP no modo interativo:**
    
    ```bash
    cupp -i
    ```
    
2. **Preencha as informações solicitadas:**
    
    ```
    > First Name: William
    > Surname: Gates
    > Nickname: Bill
    > Birthdate (DDMMYYYY): 28101955
    
    > Partners) name: Melinda
    > Partners) nickname: Ann
    > Partners) birthdate (DDMMYYYY): 15081964
    
    > Child's name: Jennifer
    > Child's nickname: Jenn
    > Child's birthdate (DDMMYYYY): 26041996
    
    > Pet's name: Nila
    > Company name: Microsoft
    
    > Do you want to add some key words about the victim? Y/[N]: Phoebe,Rory
    > Do you want to add special chars at the end of words? Y/[N]: y
    > Do you want to add some random numbers at the end of words? Y/[N]: y
    > Leet mode? (i.e. leet = 1337) Y/[N]: y
    ```
    
3. **Resultado final:**
    
    A lista personalizada de palavras será salva como `william.txt` e conterá cerca de 43.000 palavras.
    

**Comandos para Filtrar a Lista de Palavras:**

A lista gerada pode ser refinada para atender a políticas de senha específicas, como comprimento mínimo, caracteres especiais e números.

```bash
sed -ri '/^.{,7}$/d' william.txt            # Remove senhas com menos de 8 caracteres
sed -ri '/[!-/:-@\[-`\{-~]+/!d' william.txt # Remove senhas sem caracteres especiais
sed -ri '/[0-9]+/!d' william.txt            # Remove senhas sem números
```

Após aplicar esses filtros, a lista é reduzida para aproximadamente 13.000 senhas.

### 2. **Permutações e Mangling da Lista de Palavras**

Para aumentar as chances de sucesso, você pode criar permutações e variações da lista. Ferramentas como `rsmangler` e `The Mentalist` são úteis para esse propósito. No entanto, inicialmente, você pode usar a lista gerada sem mangling e, se necessário, voltar para adicionar mais variações.

### 3. **Criando uma Lista de Nomes de Usuário Personalizada**

Além da lista de senhas, criar uma lista de nomes de usuário personalizados pode ser benéfico. Um exemplo é usar a ferramenta `Username Anarchy`.

**Passos para usar o Username Anarchy:**

1. **Clone o repositório:**
    
    ```bash
    git clone https://github.com/urbanadventurer/username-anarchy.git
    ```
    
2. **Gere a lista de nomes de usuário:**
    
    ```bash
    ./username-anarchy Bill Gates > bill.txt
    ```
    

Você agora terá listas de nomes de usuário e senhas personalizadas preparadas para atacar o servidor SSH ou outras aplicações.

### Resumo

1. Use o CUPP para criar uma lista personalizada de senhas com base nas informações coletadas.
2. Aplique filtros para atender às políticas de senha específicas.
3. Considere usar ferramentas de mangling para criar variações da lista.
4. Crie uma lista personalizada de nomes de usuário com `Username Anarchy`.

Com essas listas, você estará bem preparado para realizar ataques de força bruta ou outras formas de teste de penetração.
