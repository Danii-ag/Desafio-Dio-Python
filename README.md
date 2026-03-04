# 🌟Desafio Dio - Otimização de Sistema bancário
## 💡Descrição do desafio:
"Neste desafio, você terá a oportunidade de otimizar o Sistema Bancário previamente desenvolvido com o uso de funções Python. O objetivo é aprimorar a estrutura e a eficiência do sistema, implementando as operações de depósito, saque e extrato em funções específicas. Você terá a chance de refatorar o código existente, dividindo-o em funções reutilizáveis, facilitando a manutenção e o entendimento do sistema como um todo. Prepare-se para aplicar conceitos avançados de programação e demonstrar sua habilidade em criar soluções mais elegantes e eficientes utilizando Python.

---
### 📋 Pré-requisitos:

#### 💸Função sacar:
* A função saque deve receber os argumentos apenas por nome ( Keyword only).
  *  Sugestão de argumentos: saldo, valor, extrato, limite, numero_saques, limite_saques
* Sugestão de retorno: saldo, extrato

#### 💰Deposito:
* A função depósito deve receber os argumentos apenas por posição (positional only);
  * Sugestão de argumentos: saldo, valor, extrato;
  * Sugestão retorno: saldo e extrato.

#### 🧾Extrato:
* A função extrato deve receber os argumentos por posição e por nom e (positional only e keryword only);
  * Argumentos posicionais: saldo;
  * Argumentos nomeados: extrato.

#### 👤Criar usuário:
* O programa deve armazenar os usuarios, eu uma lista, um usuário é composto por: nome, data de nascimento, CPF e endereço;
* O endereço é uma string com o formato : logradouro - N - bairro - cidade/sigla estado;
* Deve ser armazenado apenas os números do CPF;
* Não deve haver dois usuários com o mesmo CPF

#### 🏦Criar conta corrente:
* O programa deve armazenar contas em uma lista;
  * Uma conta é composta por: agência, número conta, e usuário;
* O número da conta é sequencial, iniciado em 1;
* O número da agência é fixo: "0001";
* O usuário pode ter mais de uma conta, mas uma conta pertence somente a um uisuário.


```
‼️Dica: Para vincular um usuário a uma conta filtre a lista de usuários buscando o número do CPF
```

