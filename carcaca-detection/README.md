# Detector de Lesões em Carcaças Bovinas

## Estrutura do Projeto

```
carcaca-detection/
├── data/
│   ├── train/           # Dataset com imagens e anotações
│   ├── carcaca.names    # Nomes das classes
│   ├── carcaca.data     # Configuração do dataset
│   ├── train.txt        # Lista de imagens de treino
│   └── valid.txt        # Lista de imagens de validação
├── cfg/
│   └── carcaca-yolov3-tiny.cfg  # Configuração do modelo
├── weights/             # Pesos pré-treinados
├── backup/              # Checkpoints durante o treino
├── darknet_src/         # Código fonte do Darknet
├── train.bat            # Script para treinar o modelo
└── test.bat             # Script para testar o modelo
```

## Dataset

- **Total de imagens**: 598
- **Classes**: 3 (classe0, classe1, classe2)
- **Divisão**: 80% treino (480 imagens) / 20% validação (118 imagens)
- **Formato**: YOLO (anotações em formato darknet)

## Como Treinar

1. Execute o arquivo `train.bat` para iniciar o treinamento:
   ```
   train.bat
   ```

2. O treinamento irá:
   - Carregar os pesos pré-treinados do YOLOv3
   - Treinar por 6000 iterações
   - Salvar checkpoints a cada 1000 iterações em `backup/`
   - Mostrar mAP (mean Average Precision) durante o treino

## Como Testar

1. Após o treinamento, execute `test.bat` para testar o modelo:
   ```
   test.bat
   ```

2. O script irá carregar o melhor modelo salvo e permitir testar em novas imagens.

## Configurações do Modelo

- **Arquitetura**: YOLOv3-tiny (versão leve e rápida)
- **Resolução**: 416x416 pixels
- **Batch size**: 64
- **Learning rate**: 0.001
- **Máximo de iterações**: 6000

## Monitoramento

Durante o treinamento, você verá informações como:
- Loss (erro)
- mAP (mean Average Precision)
- Tempo por iteração
- Checkpoints salvos

O modelo será salvo automaticamente quando alcançar o melhor mAP em `backup/carcaca-yolov3-tiny_best.weights`.