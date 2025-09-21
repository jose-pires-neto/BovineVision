# 🥩 Sistema de Detecção de Lesões em Carcaças Bovinas

Sistema automatizado para detecção de lesões em carcaças bovinas utilizando YOLO v3-tiny e interface web em Flask.

## 📋 Índice

- [Sobre o Projeto](#sobre-o-projeto)
- [Características](#características)
- [Tecnologias Utilizadas](#tecnologias-utilizadas)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Pré-requisitos](#pré-requisitos)
- [Instalação](#instalação)
- [Configuração](#configuração)
- [Como Usar](#como-usar)
- [Treinamento do Modelo](#treinamento-do-modelo)
- [API](#api)
- [Solução de Problemas](#solução-de-problemas)
- [Contribuindo](#contribuindo)
- [Licença](#licença)

## 📖 Sobre o Projeto

Este sistema foi desenvolvido como parte de um Trabalho de Conclusão de Curso (TCC) para automatizar a detecção de lesões em carcaças bovinas no processo de inspeção sanitária. O projeto utiliza técnicas de deep learning com a arquitetura YOLO v3-tiny para realizar detecção em tempo real.

### Tipos de Lesões Detectadas

- **Lesão Tipo 1**: lesao_tipo_1
- **Lesão Tipo 2**: lesao_tipo_2
- **Lesão Tipo 3**: lesao_tipo_3

## ✨ Características

- 🎯 **Detecção em Tempo Real**: Processamento rápido de imagens usando YOLO v3-tiny
- 🌐 **Interface Web Intuitiva**: Frontend responsivo e fácil de usar
- 📱 **Responsivo**: Funciona em desktop e dispositivos móveis
- 🖼️ **Drag & Drop**: Suporte para arrastar e soltar imagens
- 📊 **Visualização de Resultados**: Exibição das detecções com níveis de confiança
- 🔄 **Processamento Assíncrono**: Upload e processamento sem bloqueio da interface

## 🛠️ Tecnologias Utilizadas

### Backend
- **Python 3.8+**
- **Flask 2.3.3** - Framework web
- **OpenCV 4.8.1** - Processamento de imagens
- **NumPy 1.24.3** - Computação numérica
- **Darknet** - Framework para YOLO

### Frontend
- **HTML5/CSS3**
- **JavaScript (Vanilla)**
- **Design Responsivo**

### Machine Learning
- **YOLO v3-tiny** - Arquitetura de detecção de objetos
- **Roboflow** - Preparação e anotação do dataset

## 📁 Estrutura do Projeto

```
TCC-Carcaça/
├── app.py                      # Aplicação Flask principal
├── requirements.txt            # Dependências Python
├── README.md                   # Documentação
├── test_detection.py          # Script de teste
│
├── templates/                  # Templates HTML
│   └── index.html             # Interface principal
│
├── uploads/                    # Imagens enviadas pelos usuários
├── results/                    # Imagens processadas com detecções
│
├── carcaca-detection/         # Configuração do modelo YOLO
│   ├── data/
│   │   ├── carcaca.data       # Configuração do dataset
│   │   ├── carcaca.names      # Classes de lesões
│   │   ├── train.txt          # Lista de imagens de treino
│   │   ├── valid.txt          # Lista de imagens de validação
│   │   └── train/             # Dataset de treinamento
│   │       ├── *.jpg          # Imagens
│   │       └── *.txt          # Anotações YOLO
│   │
│   ├── cfg/
│   │   └── carcaca-yolov3-tiny.cfg  # Configuração da rede
│   │
│   ├── backup/
│   │   └── carcaca-yolov3-tiny_final.weights  # Pesos treinados
│   │
│   └── darknet_src/           # Código fonte do Darknet
│       └── build/darknet/x64/ # Executável compilado
│
└── darknet_src/               # Backup do Darknet (se necessário)
```

## 🔧 Pré-requisitos

### Sistema Operacional
- Windows 10/11 (versão atual)
- Linux Ubuntu 18.04+ (alternativo)
- macOS 10.15+ (alternativo)

### Software Necessário
- **Python 3.8 ou superior**
- **Git** (para clonagem do repositório)
- **Visual Studio Build Tools** (Windows) ou **GCC** (Linux/macOS)

### Hardware Recomendado
- **RAM**: 8GB mínimo, 16GB recomendado
- **GPU**: NVIDIA com CUDA (opcional, para aceleração)
- **CPU**: Intel i5 ou AMD Ryzen 5 equivalente
- **Armazenamento**: 5GB de espaço livre

## 🚀 Instalação

### 1. Clone o Repositório

```bash
git clone https://github.com/seu-usuario/TCC-Carcaca.git
cd TCC-Carcaca
```

### 2. Crie um Ambiente Virtual

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as Dependências

```bash
pip install -r requirements.txt
```

### 4. Verificar Estrutura do Darknet

Certifique-se de que o executável do Darknet esteja no local correto:

**Windows:**
```
carcaca-detection/darknet_src/build/darknet/x64/darknet_no_gpu.exe
```

**Linux/macOS:**
```
carcaca-detection/darknet_src/build/darknet/darknet
```

## ⚙️ Configuração

### 1. Configuração do Dataset

O arquivo `carcaca-detection/data/carcaca.data` deve conter:

```ini
classes = 3
train = data/train.txt
valid = data/valid.txt
names = data/carcaca.names
backup = backup/
```

### 2. Classes de Lesões

O arquivo `carcaca-detection/data/carcaca.names` deve conter:

```
lesao_tipo_1
lesao_tipo_2
lesao_tipo_3
```

### 3. Verificar Pesos do Modelo

Certifique-se de que o arquivo de pesos esteja presente:
```
carcaca-detection/backup/carcaca-yolov3-tiny_final.weights
```

## 🎮 Como Usar

### 1. Executar a Aplicação

```bash
python app.py
```

A aplicação estará disponível em: `http://localhost:5000`

### 2. Interface Web

1. **Acesse** `http://localhost:5000` no seu navegador
2. **Faça upload** de uma imagem arrastando e soltando ou clicando em "Selecionar Imagem"
3. **Aguarde** o processamento (alguns segundos)
4. **Visualize** os resultados com as lesões detectadas e níveis de confiança

### 3. Formatos Suportados

- **Imagens**: JPG, JPEG, PNG, GIF, BMP
- **Tamanho máximo**: 16MB

## 🧠 Treinamento do Modelo

### 1. Preparação do Dataset

#### Usando Roboflow (Recomendado)

1. **Crie uma conta** no [Roboflow](https://roboflow.com)
2. **Faça upload** das suas imagens de carcaças
3. **Anote as lesões** usando as ferramentas de anotação
4. **Configure as classes**:
   - lesao_tipo_1
   - lesao_tipo_2
   - lesao_tipo_3
5. **Exporte** no formato YOLO v5 PyTorch
6. **Extraia** o dataset na pasta `carcaca-detection/data/train/`

#### Estrutura Manual do Dataset

Se preferir anotar manualmente, organize assim:

```
carcaca-detection/data/train/
├── imagem001.jpg
├── imagem001.txt    # Anotações no formato YOLO
├── imagem002.jpg
├── imagem002.txt
└── ...
```

**Formato das Anotações (*.txt):**
```
classe x_centro y_centro largura altura
```

Exemplo:
```
0 0.5 0.3 0.2 0.1
2 0.7 0.8 0.15 0.12
```

### 2. Configuração para Treinamento

#### Editar Configuração da Rede

No arquivo `carcaca-detection/cfg/carcaca-yolov3-tiny.cfg`:

1. **Para treinamento**, altere no início:
```ini
[net]
# Training
batch=64
subdivisions=16
```

2. **Para teste**, altere para:
```ini
[net]
# Testing
batch=1
subdivisions=1
```

#### Ajustar Número de Classes

Encontre as seções `[yolo]` e altere:
```ini
classes=3
```

Encontre as seções `[convolutional]` antes de cada `[yolo]` e ajuste:
```ini
filters=24  # (classes + 5) * 3 = (3 + 5) * 3 = 24
```

### 3. Comando de Treinamento

**Windows:**
```bash
cd carcaca-detection
darknet_src\build\darknet\x64\darknet_no_gpu.exe detector train data\carcaca.data cfg\carcaca-yolov3-tiny.cfg -map
```

**Linux/macOS:**
```bash
cd carcaca-detection
./darknet_src/build/darknet/darknet detector train data/carcaca.data cfg/carcaca-yolov3-tiny.cfg -map
```

### 4. Monitoramento do Treinamento

- Os pesos são salvos a cada 1000 iterações em `backup/`
- O treinamento é considerado bom quando:
  - **Loss** < 0.5
  - **mAP** > 0.7
  - **Avg IOU** > 0.6

### 5. Usar Pesos Pré-treinados (Opcional)

Para acelerar o treinamento, baixe pesos pré-treinados:

```bash
# Baixar pesos do YOLOv3-tiny
wget https://pjreddie.com/media/files/yolov3-tiny.weights

# Usar no treinamento
darknet_src\build\darknet\x64\darknet_no_gpu.exe detector train data\carcaca.data cfg\carcaca-yolov3-tiny.cfg yolov3-tiny.weights
```

## 🔗 API

### Endpoint de Upload

**POST** `/upload`

**Parâmetros:**
- `file`: Arquivo de imagem (multipart/form-data)

**Resposta de Sucesso:**
```json
{
    "success": true,
    "detections": [
        {
            "class": "lesao_tipo_1",
            "confidence": 85.5
        }
    ],
    "original_image": "imagem.jpg",
    "result_image": "result_imagem.jpg",
    "raw_output": "...",
    "yolo_success": true
}
```

**Resposta de Erro:**
```json
{
    "success": false,
    "error": "Mensagem de erro"
}
```

### Servir Arquivos

- **GET** `/uploads/<filename>` - Imagens originais
- **GET** `/results/<filename>` - Imagens com detecções

## 🔧 Solução de Problemas

### Problema: Nenhuma lesão detectada

**Possíveis causas:**
1. **Threshold muito alto** - Reduza o valor no `app.py` (linha 61)
2. **Modelo não treinado** - Verifique se o arquivo `.weights` existe e tem tamanho > 10MB
3. **Imagem sem lesões** - Teste com imagens que você sabe que contêm lesões

**Solução:**
```python
# Em app.py, linha 61, reduza o threshold:
cmd_str_rel = f'"{darknet_exe_rel}" detector test "{data_file_rel}" "{config_file_rel}" "{weights_file_rel}" "{abs_image_path}" -thresh 0.1 -dont_show'
```

### Problema: Erro "Cannot load image"

**Causa**: Arquivos de labels faltando

**Solução**: Os avisos "Cannot load image data/labels/..." são normais e não afetam a detecção.

### Problema: Aplicação não inicia

**Verificações:**
1. **Python instalado**: `python --version`
2. **Dependências instaladas**: `pip list`
3. **Porta 5000 livre**: Use `netstat -an | findstr 5000`

### Problema: Detecções imprecisas

**Soluções:**
1. **Retreinar** com mais dados
2. **Ajustar anchors** para seu dataset
3. **Aumentar epochs** de treinamento
4. **Validar anotações** no dataset

## 📊 Testando o Modelo

### Teste Manual

```bash
cd carcaca-detection
darknet_src\build\darknet\x64\darknet_no_gpu.exe detector test data\carcaca.data cfg\carcaca-yolov3-tiny.cfg backup\carcaca-yolov3-tiny_final.weights data\train\sua_imagem.jpg -thresh 0.1
```

### Script de Teste

Execute o script de teste incluído:

```bash
python test_detection.py
```

## 🤝 Contribuindo

1. **Fork** o projeto
2. **Crie** uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. **Commit** suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. **Push** para a branch (`git push origin feature/AmazingFeature`)
5. **Abra** um Pull Request

### Guidelines de Contribuição

- Mantenha o código limpo e documentado
- Adicione testes para novas funcionalidades
- Siga as convenções de nomenclatura Python (PEP 8)
- Atualize a documentação quando necessário

## 📝 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 👨‍💻 Autor

**[Seu Nome]**
- Email: [seu.email@exemplo.com]
- LinkedIn: [seu-linkedin]
- GitHub: [@seu-usuario](https://github.com/seu-usuario)

## 🙏 Agradecimentos

- **Orientador(a)**: [Nome do orientador]
- **Instituição**: [Nome da universidade]
- **Roboflow**: Pela plataforma de anotação de dados
- **Darknet/YOLO**: Pela arquitetura de detecção de objetos
- **Comunidade Open Source**: Por todas as ferramentas utilizadas

## 📈 Resultados e Métricas

### Performance do Modelo

- **mAP (mean Average Precision)**: XX%
- **Precisão**: XX%
- **Recall**: XX%
- **F1-Score**: XX%

### Tempo de Processamento

- **CPU**: ~2-5 segundos por imagem
- **GPU**: ~0.5-1 segundo por imagem

## 🔮 Próximos Passos

- [ ] Implementar detecção em tempo real via webcam
- [ ] Adicionar mais tipos de lesões
- [ ] Implementar API REST completa
- [ ] Adicionar autenticação de usuários
- [ ] Melhorar a interface com gráficos de estatísticas
- [ ] Implementar batch processing
- [ ] Adicionar suporte para vídeos

## 📞 Suporte

Se você encontrar problemas ou tiver dúvidas:

1. **Verifique** a seção [Solução de Problemas](#solução-de-problemas)
2. **Abra** uma [Issue](https://github.com/seu-usuario/TCC-Carcaca/issues)
3. **Entre em contato** via email

---

**⭐ Se este projeto foi útil para você, considere dar uma estrela no GitHub!**