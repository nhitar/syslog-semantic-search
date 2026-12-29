# Syslog sematic search

## Инструкции по развертыванию

Сборка и настройка сети

```bash
docker build -t syslog-search .
ollama pull all-minilm
docker network create ollama-net
sudo snap set ollama host=172.17.0.1:11434
```

Развёртывание контейнера

```bash
docker run --rm \
  --name syslog-search-container \
  --add-host=host.docker.internal:host-gateway \
  -e OLLAMA_HOST=http://172.17.0.1:11434 \
  -v $(pwd)/output/templates:/home/user/templates \
  -v $(pwd)/output/embeddings:/home/user/embeddings \
  -v $(pwd)/output/cosine_matrix:/home/user/cosine_matrix \
  syslog-search:latest
```

Пример семантической схожести двух шаблонов:

```
Dec 28 <*> DESKTOP-ADPAARR kernel: [ <*> <*> <*> <*> <*>
Dec 28 <*> DESKTOP-ADPAARR kernel: [ <*> <*> <*> <*> <*> <*>
0.99919380 (близкие)
```

```
Dec 28 <*> DESKTOP-ADPAARR ollama.listener[39902]: slot <*> id 0 | task <*> | <*> <*> <*> <*> <*>
Dec 28 <*> DESKTOP-ADPAARR kernel: [ <*> <*> <*> <*> <*>
0.67369559 (отличающиеся)
```
