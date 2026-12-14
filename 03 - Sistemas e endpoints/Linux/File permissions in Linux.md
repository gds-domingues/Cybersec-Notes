---
tipo: projeto
notion_id: 1c3b843c69aa81c8bc56f2cd75ed337f
fonte_url: https://app.notion.com/p/1c3b843c69aa81c8bc56f2cd75ed337f
titulo_original: File permissions in Linux
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
tags_originais:
- Linux
ultima_edicao_origem: '2025-03-27T17:38:26.283Z'
tags:
- area/sistemas-e-endpoints
- tipo/projeto
- origem/gds-defence
- tecnologia/linux
estado_importacao: parcial
cobertura_conteudo: a_revisar
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- A fonte está marcada como rascunho/importação incompleta; confirmar a versão de origem e a cobertura antes de fechar.
---
# File permissions in Linux

## Project description

The research team within our organization is in the process of enhancing file permissions for specific files and directories housed in the projects directory. The current permissions fall short of aligning with the requisite authorization levels. Addressing and rectifying these permissions is crucial for bolstering the security of our system. To accomplish this, I undertook the following steps:


## Check file and directory details

The <i>first line</i> of the presented screenshot unveils the command I entered, with subsequent lines unfolding the corresponding output. The code systematically assembles a comprehensive list of all items within the <i>"projects"</i> directory. The utilization of the <b><code>ls</code></b> command, coupled with the <b><code>-la</code></b> option, yields a detailed inventory of file contents, inclusive of those typically hidden. The output discloses the presence of a singular directory denoted as <i>"drafts,"</i> a discreetly stored file identified as <i>".project\_x.txt,"</i> and an additional five project files. Each entry in the <i>first column</i> features a <i>10-character string</i> signifying the permissions assigned to the respective file or directory.

## Describe the permissions string

The 10-character string provides a comprehensive breakdown of file permissions, offering insights into authorized access and specific rights. Each character in the string plays a crucial role in unraveling details about the file. Here's a concise overview:

- <b>1st character:</b> This character, either 'd' or a hyphen (-), specifies the file type. 'd' indicates a directory, while a hyphen (-) signifies a regular file.
- <b>2nd-4th characters:</b> These characters denote user permissions—read (r), write (w), and execute (x). A hyphen (-) in place of a permission character signifies the absence of that specific permission for the user.
- <b>5th-7th characters:</b> Similarly, these characters indicate group permissions—read (r), write (w), and execute (x). A hyphen (-) denotes the lack of a particular permission for the group.
- <b>8th-10th characters:</b> These characters represent permissions for others (users not in the specified user or group). A hyphen (-) indicates the absence of a specific permission for others.

For example, in the permissions string -rw-rw-r--, applied to 'project\_t.txt,' the initial hyphen (-) indicates that it's a file. The characters 'rw-' for user permissions convey read and write access, while 'rw-' for group permissions implies read and write access as well. The absence of execute permissions is denoted by '---' for both user and group. The last three characters 'r--' indicate that others have only read access. This systematic format facilitates a quick understanding of file attributes and access rights for efficient management.

## Change file permissions

In response to the organization's policy restricting write access for 'other' users to any of their files, I referenced the file permissions that were previously retrieved. Specifically, I identified that 'project\_k.txt' required the removal of write access for 'other' users.

The subsequent code snippet illustrates the implementation of this adjustment using Linux commands:

```shell
bashCopy code
# Display current file permissions for project_k.txt
$ ls -l project_k.txt

# Before modification, the output might resemble: -rw-rw-r--

# Remove write access for 'other' users
$ chmod o-w project_k.txt

# Verify the changes
$ ls -l project_k.txt

# After modification, the output should now be: -rw-rw-r--
```

This sequence of Linux commands efficiently removes the write permission for 'other' users on 'project\_k.txt,' aligning with the organization's access control requirements. The 'chmod' command is employed to modify file permissions, specifically targeting the 'other' category and revoking the write permission. The subsequent verification confirms the successful implementation of the specified changes.


## Change file permissions on a hidden file

In response to the recent archival of 'project\_x.txt' by the research team at our organization, the objective was clear: eliminate write access for everyone while preserving read access for both the user and the group. The provided code snippet outlines the executed Linux commands and their corresponding outputs.

```shell
bashCopy code
# Display current file permissions for .project_x.txt (hidden file)
$ ls -l .project_x.txt

# Before modification, the output might resemble: -rw-rw-r--

# Remove write permissions for the user
$ chmod u-w .project_x.txt

# Remove write permissions for the group
$ chmod g-w .project_x.txt

# Add read permissions for the group
$ chmod g+r .project_x.txt

# Verify the changes
$ ls -l .project_x.txt

# After modification, the output should now be: -r--r--r--
```

In this example, the 'chmod' command is employed to make precise adjustments to file permissions. Initially, the existing permissions for '.project\_x.txt' are displayed, indicating read and write access for both user and group. Subsequently, 'u-w' removes write permissions for the user, 'g-w' removes write permissions for the group, and 'g+r' adds read permissions for the group. The final verification confirms the successful modification of permissions, aligning with the research team's stipulations for 'project\_x.txt'.


To adhere to my organization's directive of granting exclusive access to the 'researcher2' user for the 'drafts' directory and its contents, with no other users having execute permissions, I utilized the following Linux commands, as illustrated in the provided code snippet:

```shell
bashCopy code
# Display current directory permissions for 'drafts'
$ ls -la drafts

# Before modification, the output might show execute permissions for the group: drwxr-xr-x

# Remove execute permissions for the group
$ chmod g-x drafts

# Verify the changes
$ ls -la drafts

# After modification, the output should now be: drwxr--r--
```

This sequence of commands commences by examining the existing permissions for the 'drafts' directory, providing a baseline for subsequent modifications. Recognizing that the group has execute permissions, the 'chmod' command is employed to specifically remove execute permissions for the group ('g-x'). The final verification confirms the successful adjustment, ensuring that only the 'researcher2' user retains execute access, aligning with the organization's access requirements.

In summary, the approach involved a meticulous assessment of permissions using 'ls -la,' informing subsequent decisions, followed by the strategic application of 'chmod' commands to achieve the desired level of authorization for files and directories within the 'projects' directory. This systematic process facilitated the fine-tuning of permissions in accordance with organizational specifications.

To adhere to my organization's directive of granting exclusive access to the 'researcher2' user for the 'drafts' directory and its contents, with no other users having execute permissions, I utilized the following Linux commands, as illustrated in the provided code snippet:

```shell
bashCopy code
# Display current directory permissions for 'drafts'
$ ls -la drafts

# Before modification, the output might show execute permissions for the group: drwxr-xr-x

# Remove execute permissions for the group
$ chmod g-x drafts

# Verify the changes
$ ls -la drafts

# After modification, the output should now be: drwxr--r--
```

This sequence of commands commences by examining the existing permissions for the 'drafts' directory, providing a baseline for subsequent modifications. Recognizing that the group has execute permissions, the 'chmod' command is employed to specifically remove execute permissions for the group ('g-x'). The final verification confirms the successful adjustment, ensuring that only the 'researcher2' user retains execute access, aligning with the organization's access requirements.


<h2>
Summary 
</h2>

The approach involved a meticulous assessment of permissions using 'ls -la,' informing subsequent decisions, followed by the strategic application of 'chmod' commands to achieve the desired level of authorization for files and directories within the 'projects' directory. This systematic process facilitated the fine-tuning of permissions in accordance with organizational specifications.

## Propriedades no Notion

- **Tags** — ["Linux"]

Área: [[Mapa - Sistemas e endpoints]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81c8bc56f2cd75ed337f)

## Anexos da exportação GDS Defense

![[ 99 - Anexos/GDS Defence/attachments/a93155de-7e6e-468c-868c-549ab2b958ba/Untitled.png]]
![[ 99 - Anexos/GDS Defence/attachments/0df88361-e40a-4aee-9a81-cd7b3a1d65fa/Untitled.png]]
![[ 99 - Anexos/GDS Defence/attachments/a07233b8-7d23-48df-875a-5704237e78d3/Untitled.png]]
![[ 99 - Anexos/GDS Defence/attachments/5c47af9f-22ed-44d4-b19e-b7136c321719/Untitled.png]]
