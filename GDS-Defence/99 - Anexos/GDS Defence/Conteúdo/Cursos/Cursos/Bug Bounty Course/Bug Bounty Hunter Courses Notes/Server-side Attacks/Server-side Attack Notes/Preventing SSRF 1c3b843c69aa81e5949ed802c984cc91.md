# Preventing SSRF

Tags: SSRF
Página: 6

### Prevenção e Mitigação de SSRF

Após discutirmos como identificar e explorar vulnerabilidades SSRF, vamos nos aprofundar nas técnicas de prevenção e mitigação de SSRF.

### Prevenção

Mitigações e contramedidas contra vulnerabilidades SSRF podem ser implementadas nas camadas de aplicação web ou rede. Se a aplicação web busca dados de um host remoto com base na entrada do usuário, medidas de segurança adequadas são cruciais para prevenir cenários de SSRF.

- **Verificação de Origem Remota**:
    - A origem remota de onde os dados são buscados deve ser verificada contra uma lista de permissões (whitelist) para evitar que um atacante force o servidor a fazer requisições contra origens arbitrárias. Uma lista de permissões impede que um atacante faça solicitações não intencionadas a sistemas internos.
- **Restrição de Esquema e Protocolo de URL**:
    - O esquema de URL e o protocolo usado na requisição devem ser restritos para evitar que atacantes forneçam protocolos arbitrários. Em vez disso, eles devem ser codificados ou verificados contra uma lista de permissões.
- **Sanitização de Entrada**:
    - Como em qualquer entrada do usuário, a sanitização de entrada pode ajudar a prevenir comportamentos inesperados que podem levar a vulnerabilidades SSRF.

### Camada de Rede

Na camada de rede, regras de firewall apropriadas podem prevenir requisições de saída para sistemas remotos inesperados. Se implementada corretamente, uma configuração de firewall restritiva pode mitigar vulnerabilidades SSRF na aplicação web ao descartar qualquer requisição de saída para sistemas alvo potencialmente interessantes. Além disso, a segmentação de rede pode impedir que atacantes explorem vulnerabilidades SSRF para acessar sistemas internos.

Para mais detalhes sobre as medidas de mitigação de SSRF, confira a OWASP SSRF Prevention Cheat Sheet.